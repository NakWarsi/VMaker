#!/usr/bin/env python3
"""
Gradio Web Interface for Text-to-Image Generation
Provides a user-friendly web interface for AI-based image generation
"""

import gradio as gr
import os
import tempfile
from text_to_image import TextToImageGenerator
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GradioInterface:
    def __init__(self):
        """Initialize the Gradio interface"""
        self.generator = None
        self.available_models = [
            "runwayml/stable-diffusion-v1-5",
            "stabilityai/stable-diffusion-2-1",
            "CompVis/stable-diffusion-v1-4"
        ]
        
    def initialize_generator(self, model_name):
        """Initialize the text-to-image generator"""
        try:
            self.generator = TextToImageGenerator(model_name=model_name)
            return f"✅ Model '{model_name}' loaded successfully!"
        except Exception as e:
            return f"❌ Error loading model: {str(e)}"
    
    def generate_image(self, prompt, style, width, height, steps, guidance, seed):
        """Generate image from text prompt"""
        if not prompt.strip():
            return None, "Please enter a text prompt to generate an image."
        
        try:
            # Initialize generator if not already done
            if self.generator is None:
                status = self.initialize_generator("runwayml/stable-diffusion-v1-5")
                if "❌" in status:
                    return None, status
            
            # Create temporary file
            with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp_file:
                output_path = tmp_file.name
            
            # Generate image
            if style != "realistic":
                result_path = self.generator.generate_image_with_style(
                    prompt, style, output_path, width, height, steps, guidance
                )
            else:
                result_path = self.generator.generate_image(
                    prompt, output_path, width, height, steps, guidance, seed if seed > 0 else None
                )
            
            return result_path, f"✅ Image generated successfully! Size: {width}x{height}"
            
        except Exception as e:
            logger.error(f"Error generating image: {e}")
            return None, f"❌ Error generating image: {str(e)}"
    
    def generate_variations(self, image, num_variations, strength):
        """Generate variations of an uploaded image"""
        if image is None:
            return None, "Please upload an image first."
        
        try:
            # Initialize generator if not already done
            if self.generator is None:
                status = self.initialize_generator("runwayml/stable-diffusion-v1-5")
                if "❌" in status:
                    return None, status
            
            # Save uploaded image temporarily
            with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp_file:
                base_image_path = tmp_file.name
                image.save(base_image_path)
            
            # Create variations directory
            variations_dir = tempfile.mkdtemp()
            
            # Generate variations
            variations = self.generator.generate_image_variations(
                base_image_path, variations_dir, num_variations, strength
            )
            
            # Clean up base image
            os.unlink(base_image_path)
            
            return variations, f"✅ Generated {len(variations)} variations!"
            
        except Exception as e:
            logger.error(f"Error generating variations: {e}")
            return None, f"❌ Error generating variations: {str(e)}"
    
    def analyze_image(self, image):
        """Analyze uploaded image"""
        if image is None:
            return "Please upload an image to analyze."
        
        try:
            # Initialize generator if not already done
            if self.generator is None:
                status = self.initialize_generator("runwayml/stable-diffusion-v1-5")
                if "❌" in status:
                    return status
            
            # Save uploaded image temporarily
            with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp_file:
                image_path = tmp_file.name
                image.save(image_path)
            
            # Analyze image
            analysis = self.generator.analyze_image(image_path)
            
            # Clean up
            os.unlink(image_path)
            
            # Format results
            result = f"""
📊 Image Analysis Results:
• Dimensions: {analysis['width']}x{analysis['height']}
• Mode: {analysis['mode']}
• Brightness: {analysis['brightness']:.2f}
• Contrast: {analysis['contrast']:.2f}
• Mean Color (RGB): {[f'{c:.1f}' for c in analysis['mean_color']]}
• Color Std: {[f'{c:.1f}' for c in analysis['std_color']]}
            """
            
            return result
            
        except Exception as e:
            logger.error(f"Error analyzing image: {e}")
            return f"❌ Error analyzing image: {str(e)}"
    
    def create_interface(self):
        """Create the Gradio interface"""
        
        # Custom CSS for better styling
        css = """
        .gradio-container {
            max-width: 1200px !important;
        }
        .main-header {
            text-align: center;
            color: #2c3e50;
            margin-bottom: 20px;
        }
        .model-info {
            background-color: #f8f9fa;
            padding: 15px;
            border-radius: 8px;
            margin-bottom: 20px;
        }
        """
        
        with gr.Blocks(css=css, title="AI Text-to-Image Generator") as interface:
            
            # Header
            gr.HTML("""
                <div class="main-header">
                    <h1>🎨 AI Text-to-Image Generator</h1>
                    <p>Create stunning images from text descriptions using AI models</p>
                </div>
            """)
            
            # Model Information
            with gr.Row():
                with gr.Column():
                    gr.HTML("""
                        <div class="model-info">
                            <h3>📋 Available Features</h3>
                            <ul>
                                <li><strong>Text-to-Image:</strong> Generate images from text prompts</li>
                                <li><strong>Style Control:</strong> Apply different artistic styles</li>
                                <li><strong>Image Variations:</strong> Create variations of existing images</li>
                                <li><strong>Image Analysis:</strong> Analyze image properties and statistics</li>
                            </ul>
                        </div>
                    """)
            
            # Main Image Generation Tab
            with gr.Tab("🎨 Generate Image"):
                with gr.Row():
                    with gr.Column(scale=2):
                        prompt_input = gr.Textbox(
                            label="Describe the image you want to generate",
                            placeholder="A beautiful sunset over mountains with a lake in the foreground",
                            lines=3
                        )
                        
                        with gr.Row():
                            style_dropdown = gr.Dropdown(
                                choices=["realistic", "artistic", "cartoon", "anime", "photographic"],
                                value="realistic",
                                label="Style"
                            )
                            model_dropdown = gr.Dropdown(
                                choices=self.available_models,
                                value=self.available_models[0],
                                label="Model"
                            )
                        
                        with gr.Row():
                            width_slider = gr.Slider(
                                minimum=256,
                                maximum=1024,
                                value=512,
                                step=64,
                                label="Width"
                            )
                            height_slider = gr.Slider(
                                minimum=256,
                                maximum=1024,
                                value=512,
                                step=64,
                                label="Height"
                            )
                        
                        with gr.Row():
                            steps_slider = gr.Slider(
                                minimum=10,
                                maximum=100,
                                value=50,
                                step=5,
                                label="Inference Steps"
                            )
                            guidance_slider = gr.Slider(
                                minimum=1.0,
                                maximum=20.0,
                                value=7.5,
                                step=0.5,
                                label="Guidance Scale"
                            )
                        
                        seed_input = gr.Number(
                            value=0,
                            label="Seed (0 for random)",
                            minimum=0
                        )
                        
                        generate_button = gr.Button("🎨 Generate Image", variant="primary")
                    
                    with gr.Column(scale=1):
                        image_output = gr.Image(label="Generated Image")
                        status_output = gr.Textbox(label="Status", interactive=False)
            
            # Image Variations Tab
            with gr.Tab("🔄 Image Variations"):
                with gr.Row():
                    with gr.Column(scale=1):
                        upload_image = gr.Image(label="Upload Base Image")
                        
                        with gr.Row():
                            variations_slider = gr.Slider(
                                minimum=1,
                                maximum=8,
                                value=4,
                                step=1,
                                label="Number of Variations"
                            )
                            strength_slider = gr.Slider(
                                minimum=0.1,
                                maximum=1.0,
                                value=0.8,
                                step=0.1,
                                label="Variation Strength"
                            )
                        
                        variations_button = gr.Button("🔄 Generate Variations", variant="primary")
                    
                    with gr.Column(scale=2):
                        variations_output = gr.Gallery(
                            label="Generated Variations",
                            columns=2,
                            rows=2,
                            height="auto"
                        )
                        variations_status = gr.Textbox(label="Status", interactive=False)
            
            # Image Analysis Tab
            with gr.Tab("📊 Image Analysis"):
                with gr.Row():
                    with gr.Column(scale=1):
                        analyze_image = gr.Image(label="Upload Image to Analyze")
                        analyze_button = gr.Button("📊 Analyze Image", variant="primary")
                    
                    with gr.Column(scale=1):
                        analysis_output = gr.Textbox(
                            label="Analysis Results",
                            lines=10,
                            interactive=False
                        )
            
            # Examples Tab
            with gr.Tab("📚 Examples"):
                gr.HTML("""
                    <div style="padding: 20px;">
                        <h3>Image Generation Examples:</h3>
                        <ul>
                            <li><strong>Realistic:</strong> "A majestic lion in the African savanna at golden hour"</li>
                            <li><strong>Artistic:</strong> "A dreamy forest with floating lanterns and magical creatures"</li>
                            <li><strong>Cartoon:</strong> "A cute robot playing with a cat in a colorful garden"</li>
                            <li><strong>Anime:</strong> "A young warrior with flowing hair standing on a mountain peak"</li>
                            <li><strong>Photographic:</strong> "A professional portrait of a chef in a modern kitchen"</li>
                        </ul>
                        
                        <h3>Tips for Better Results:</h3>
                        <ul>
                            <li>Be specific and descriptive in your prompts</li>
                            <li>Use style keywords like "detailed", "high quality", "professional"</li>
                            <li>Experiment with different guidance scales (7.5-15.0)</li>
                            <li>Try different inference steps (30-70) for quality vs speed</li>
                            <li>Use seeds for reproducible results</li>
                        </ul>
                    </div>
                """)
            
            # Event handlers
            generate_button.click(
                fn=self.generate_image,
                inputs=[prompt_input, style_dropdown, width_slider, height_slider, 
                       steps_slider, guidance_slider, seed_input],
                outputs=[image_output, status_output]
            )
            
            variations_button.click(
                fn=self.generate_variations,
                inputs=[upload_image, variations_slider, strength_slider],
                outputs=[variations_output, variations_status]
            )
            
            analyze_button.click(
                fn=self.analyze_image,
                inputs=[analyze_image],
                outputs=[analysis_output]
            )
        
        return interface

def main():
    """Main function to launch the Gradio interface"""
    interface = GradioInterface()
    app = interface.create_interface()
    
    # Launch the interface
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=True,
        show_error=True
    )

if __name__ == "__main__":
    main()
