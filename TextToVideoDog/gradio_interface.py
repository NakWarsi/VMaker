#!/usr/bin/env python3
"""
Gradio Interface for Text-to-Video Generation
Provides a web-based UI for the TextToVideoGenerator
"""

import gradio as gr
import os
import tempfile
import logging
from text_to_video import TextToVideoGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GradioInterface:
    def __init__(self):
        """Initialize the Gradio interface"""
        self.generator = None
        self.available_models = [
            "damo-vilab/text-to-video-ms-1.7b",
            "cerspense/zeroscope_v2_XL",
            "stabilityai/stable-video-diffusion-img2vid-xt",
            "damo-vilab/text-to-video-ms-1.7b-fp16"
        ]
        
    def initialize_generator(self, model_name):
        """Initialize the video generator with selected model"""
        try:
            if self.generator is None or self.generator.model_name != model_name:
                logger.info(f"Initializing generator with model: {model_name}")
                # Force GPU usage if available
                import torch
                device = "cuda" if torch.cuda.is_available() else "cpu"
                self.generator = TextToVideoGenerator(model_name=model_name, device=device)
                return f"✅ Model '{model_name}' loaded successfully on {device.upper()}!"
            else:
                return f"✅ Model '{model_name}' already loaded!"
        except Exception as e:
            logger.error(f"Error initializing generator: {e}")
            return f"❌ Error loading model: {str(e)}"
    
    def generate_video(self, prompt, style, frames, fps, width, height, steps, guidance, seed):
        """Generate video from text prompt"""
        try:
            if self.generator is None:
                return None, "❌ Please initialize a model first!"
            
            if not prompt.strip():
                return None, "❌ Please enter a text prompt!"
            
            # Create temporary file for output
            with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmp_file:
                output_path = tmp_file.name
            
            # Generate video
            if style != "realistic":
                output_path = self.generator.generate_video_with_style(
                    prompt=prompt,
                    style=style,
                    output_path=output_path,
                    num_frames=frames,
                    fps=fps,
                    width=width,
                    height=height,
                    num_inference_steps=steps,
                    guidance_scale=guidance
                )
            else:
                output_path = self.generator.generate_video(
                    prompt=prompt,
                    output_path=output_path,
                    num_frames=frames,
                    fps=fps,
                    width=width,
                    height=height,
                    num_inference_steps=steps,
                    guidance_scale=guidance,
                    seed=seed if seed else None
                )
            
            return output_path, f"✅ Video generated successfully! Duration: {frames/fps:.1f}s"
            
        except Exception as e:
            logger.error(f"Error generating video: {e}")
            return None, f"❌ Error generating video: {str(e)}"
    
    def generate_variations(self, video, num_variations, strength):
        """Generate variations of uploaded video"""
        try:
            if self.generator is None:
                return None, "❌ Please initialize a model first!"
            
            if video is None:
                return None, "❌ Please upload a video first!"
            
            # Save uploaded video to temporary file
            with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmp_file:
                tmp_file.write(video.read())
                base_video_path = tmp_file.name
            
            # Generate variations
            variations = self.generator.generate_video_variations(
                base_video_path=base_video_path,
                output_dir="variations",
                num_variations=num_variations,
                strength=strength
            )
            
            # Return first variation as example
            if variations:
                return variations[0], f"✅ Generated {len(variations)} variations!"
            else:
                return None, "❌ No variations generated!"
                
        except Exception as e:
            logger.error(f"Error generating variations: {e}")
            return None, f"❌ Error generating variations: {str(e)}"
    
    def analyze_video(self, video):
        """Analyze uploaded video"""
        try:
            if self.generator is None:
                return "❌ Please initialize a model first!"
            
            if video is None:
                return "❌ Please upload a video first!"
            
            # Save uploaded video to temporary file
            with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmp_file:
                tmp_file.write(video.read())
                video_path = tmp_file.name
            
            # Analyze video
            analysis = self.generator.analyze_video(video_path)
            
            # Format analysis results
            result = f"""
**Video Analysis Results:**
- **Duration:** {analysis['duration']:.2f} seconds
- **FPS:** {analysis['fps']}
- **Resolution:** {analysis['width']}x{analysis['height']}
- **Total Frames:** {analysis['num_frames']}
- **Brightness:** {analysis['brightness']:.2f}
- **Contrast:** {analysis['contrast']:.2f}
- **Mean Color (RGB):** {analysis['mean_color']}
- **Color Std:** {analysis['std_color']}
            """
            
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing video: {e}")
            return f"❌ Error analyzing video: {str(e)}"
    
    def create_interface(self):
        """Create the Gradio interface"""
        with gr.Blocks(title="Text-to-Video Generator", theme=gr.themes.Soft()) as interface:
            gr.Markdown("# 🎬 Text-to-Video Generator")
            gr.Markdown("Generate videos from text descriptions using AI models")
            
            with gr.Row():
                with gr.Column(scale=1):
                    gr.Markdown("### Model Settings")
                    model_dropdown = gr.Dropdown(
                        choices=self.available_models,
                        value=self.available_models[0],
                        label="Select Model",
                        info="Choose the AI model for video generation"
                    )
                    init_button = gr.Button("🚀 Initialize Model", variant="primary")
                    init_status = gr.Textbox(label="Model Status", interactive=False)
                
                with gr.Column(scale=2):
                    gr.Markdown("### Video Generation")
                    
                    with gr.Row():
                        prompt_input = gr.Textbox(
                            label="Text Prompt",
                            placeholder="A cat walking in a garden with flowers...",
                            lines=3,
                            info="Describe the video you want to generate"
                        )
                    
                    with gr.Row():
                        style_dropdown = gr.Dropdown(
                            choices=["realistic", "artistic", "cartoon", "anime", "cinematic"],
                            value="realistic",
                            label="Style",
                            info="Choose the visual style for your video"
                        )
                        seed_input = gr.Number(
                            label="Seed",
                            value=None,
                            info="Random seed for reproducible results (optional)"
                        )
                    
                    with gr.Row():
                        frames_slider = gr.Slider(
                            minimum=8, maximum=64, value=16, step=8,
                            label="Number of Frames",
                            info="More frames = longer video"
                        )
                        fps_slider = gr.Slider(
                            minimum=4, maximum=30, value=8, step=1,
                            label="FPS",
                            info="Frames per second"
                        )
                    
                    with gr.Row():
                        width_slider = gr.Slider(
                            minimum=128, maximum=512, value=256, step=64,
                            label="Width",
                            info="Video width in pixels"
                        )
                        height_slider = gr.Slider(
                            minimum=128, maximum=512, value=256, step=64,
                            label="Height",
                            info="Video height in pixels"
                        )
                    
                    with gr.Row():
                        steps_slider = gr.Slider(
                            minimum=20, maximum=100, value=50, step=5,
                            label="Inference Steps",
                            info="More steps = higher quality (slower)"
                        )
                        guidance_slider = gr.Slider(
                            minimum=1.0, maximum=20.0, value=7.5, step=0.5,
                            label="Guidance Scale",
                            info="Higher values = more prompt adherence"
                        )
                    
                    generate_button = gr.Button("🎥 Generate Video", variant="primary", size="lg")
                    generation_status = gr.Textbox(label="Generation Status", interactive=False)
            
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### Generated Video")
                    video_output = gr.Video(label="Generated Video")
                
                with gr.Column():
                    gr.Markdown("### Video Variations")
                    variation_video = gr.File(label="Upload Video for Variations")
                    with gr.Row():
                        variations_slider = gr.Slider(
                            minimum=1, maximum=8, value=4, step=1,
                            label="Number of Variations"
                        )
                        strength_slider = gr.Slider(
                            minimum=0.1, maximum=1.0, value=0.8, step=0.1,
                            label="Variation Strength"
                        )
                    variations_button = gr.Button("🔄 Generate Variations")
                    variations_output = gr.Video(label="Variation Result")
                    variations_status = gr.Textbox(label="Variations Status", interactive=False)
            
            with gr.Row():
                with gr.Column():
                    gr.Markdown("### Video Analysis")
                    analysis_video = gr.File(label="Upload Video for Analysis")
                    analyze_button = gr.Button("📊 Analyze Video")
                    analysis_output = gr.Markdown(label="Analysis Results")
            
            with gr.Accordion("📚 Examples & Tips", open=False):
                gr.Markdown("""
                **Example Prompts:**
                - "A cat walking in a garden with flowers"
                - "A car driving through a city at night"
                - "A butterfly flying over a meadow"
                - "A robot dancing in a futuristic laboratory"
                - "A sunset over the ocean with waves"
                
                **Tips for Better Results:**
                - Be specific and descriptive in your prompts
                - Use style modifiers for different visual effects
                - Higher inference steps = better quality but slower generation
                - Lower resolution = faster generation
                - Use seeds for reproducible results
                
                **Supported Models:**
                - **damo-vilab/text-to-video-ms-1.7b**: Good balance of quality and speed
                - **cerspense/zeroscope_v2_XL**: High quality but slower
                - **stabilityai/stable-video-diffusion-img2vid-xt**: Image-to-video model
                """)
            
            # Event handlers
            init_button.click(
                fn=self.initialize_generator,
                inputs=[model_dropdown],
                outputs=[init_status]
            )
            
            generate_button.click(
                fn=self.generate_video,
                inputs=[
                    prompt_input, style_dropdown, frames_slider, fps_slider,
                    width_slider, height_slider, steps_slider, guidance_slider, seed_input
                ],
                outputs=[video_output, generation_status]
            )
            
            variations_button.click(
                fn=self.generate_variations,
                inputs=[variation_video, variations_slider, strength_slider],
                outputs=[variations_output, variations_status]
            )
            
            analyze_button.click(
                fn=self.analyze_video,
                inputs=[analysis_video],
                outputs=[analysis_output]
            )
        
        return interface

def main():
    """Main function to launch the Gradio interface"""
    interface = GradioInterface()
    app = interface.create_interface()
    
    print("🚀 Starting Text-to-Video Generator...")
    print("📱 Open your browser and go to: http://localhost:7861")
    print("⚠️  Note: Video generation may take several minutes depending on your hardware")
    
    app.launch(
        server_name="0.0.0.0",
        server_port=7861,  # Changed port to avoid conflicts
        share=True,
        show_error=True,
        quiet=False
    )

if __name__ == "__main__":
    main()
