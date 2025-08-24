#!/usr/bin/env python3
"""
Gradio Web Interface for Text-to-Audio Generation
Provides a user-friendly web interface for AI-based audio generation
"""

import gradio as gr
import os
import tempfile
from text_to_audio import TextToAudioGenerator
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class GradioInterface:
    def __init__(self):
        """Initialize the Gradio interface"""
        self.generator = None
        self.available_models = [
            "facebook/mms-tts-eng",
            "microsoft/speecht5_tts",
            "facebook/fastspeech2-en-ljspeech"
        ]
        
    def initialize_generator(self, model_name):
        """Initialize the text-to-audio generator"""
        try:
            self.generator = TextToAudioGenerator(model_name=model_name)
            return f"✅ Model '{model_name}' loaded successfully!"
        except Exception as e:
            return f"❌ Error loading model: {str(e)}"
    
    def generate_speech(self, text, emotion, model_name):
        """Generate speech from text"""
        if not text.strip():
            return None, "Please enter some text to convert to speech."
        
        try:
            # Initialize generator if not already done
            if self.generator is None or self.generator.model_name != model_name:
                status = self.initialize_generator(model_name)
                if "❌" in status:
                    return None, status
            
            # Create temporary file
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_file:
                output_path = tmp_file.name
            
            # Generate speech
            result_path = self.generator.generate_audio_with_emotion(
                text, emotion, output_path
            )
            
            return result_path, f"✅ Speech generated successfully! Duration: {self._get_audio_duration(result_path):.2f}s"
            
        except Exception as e:
            logger.error(f"Error generating speech: {e}")
            return None, f"❌ Error generating speech: {str(e)}"
    
    def generate_music(self, description, duration):
        """Generate music from text description"""
        if not description.strip():
            return None, "Please enter a description of the music you want to generate."
        
        try:
            # Initialize generator if not already done
            if self.generator is None:
                status = self.initialize_generator("facebook/mms-tts-eng")  # Default model
                if "❌" in status:
                    return None, status
            
            # Create temporary file
            with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmp_file:
                output_path = tmp_file.name
            
            # Generate music
            result_path = self.generator.generate_music_from_text(
                description, output_path, duration
            )
            
            if result_path:
                return result_path, f"✅ Music generated successfully! Duration: {duration}s"
            else:
                return None, "❌ Music generation not available (AudioCraft not installed)"
            
        except Exception as e:
            logger.error(f"Error generating music: {e}")
            return None, f"❌ Error generating music: {str(e)}"
    
    def _get_audio_duration(self, audio_path):
        """Get duration of audio file"""
        try:
            import librosa
            audio, sr = librosa.load(audio_path)
            return len(audio) / sr
        except:
            return 0.0
    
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
        
        with gr.Blocks(css=css, title="AI Text-to-Audio Generator") as interface:
            
            # Header
            gr.HTML("""
                <div class="main-header">
                    <h1>🎵 AI Text-to-Audio Generator</h1>
                    <p>Convert text to speech and generate music using AI models</p>
                </div>
            """)
            
            # Model Information
            with gr.Row():
                with gr.Column():
                    gr.HTML("""
                        <div class="model-info">
                            <h3>📋 Available Features</h3>
                            <ul>
                                <li><strong>Text-to-Speech:</strong> High-quality speech generation with emotion control</li>
                                <li><strong>Music Generation:</strong> AI-powered music synthesis based on text descriptions</li>
                                <li><strong>Emotion Control:</strong> Generate speech with different emotions (happy, sad, angry, neutral)</li>
                                <li><strong>Mood-Based Music:</strong> Create music based on mood keywords (happy, sad, energetic, calm)</li>
                            </ul>
                        </div>
                    """)
            
            # Speech Generation Tab
            with gr.Tab("🎤 Text-to-Speech"):
                with gr.Row():
                    with gr.Column(scale=2):
                        speech_text = gr.Textbox(
                            label="Enter text to convert to speech",
                            placeholder="Hello! This is a test of the AI text-to-speech system.",
                            lines=4
                        )
                        
                        with gr.Row():
                            emotion_dropdown = gr.Dropdown(
                                choices=["neutral", "happy", "sad", "angry"],
                                value="neutral",
                                label="Emotion"
                            )
                            model_dropdown = gr.Dropdown(
                                choices=self.available_models,
                                value=self.available_models[0],
                                label="TTS Model"
                            )
                        
                        speech_button = gr.Button("🎵 Generate Speech", variant="primary")
                    
                    with gr.Column(scale=1):
                        speech_output = gr.Audio(label="Generated Speech")
                        speech_status = gr.Textbox(label="Status", interactive=False)
            
            # Music Generation Tab
            with gr.Tab("🎼 Text-to-Music"):
                with gr.Row():
                    with gr.Column(scale=2):
                        music_description = gr.Textbox(
                            label="Describe the music you want to generate",
                            placeholder="happy upbeat music, sad melancholic melody, energetic electronic dance, calm ambient sounds",
                            lines=3
                        )
                        
                        duration_slider = gr.Slider(
                            minimum=5,
                            maximum=30,
                            value=10,
                            step=1,
                            label="Duration (seconds)"
                        )
                        
                        music_button = gr.Button("🎼 Generate Music", variant="primary")
                    
                    with gr.Column(scale=1):
                        music_output = gr.Audio(label="Generated Music")
                        music_status = gr.Textbox(label="Status", interactive=False)
            
            # Examples Tab
            with gr.Tab("📚 Examples"):
                gr.HTML("""
                    <div style="padding: 20px;">
                        <h3>Speech Examples:</h3>
                        <ul>
                            <li><strong>Neutral:</strong> "Welcome to our AI audio generation system."</li>
                            <li><strong>Happy:</strong> "Congratulations! You've successfully created amazing audio!"</li>
                            <li><strong>Sad:</strong> "I'm sorry to hear about your loss."</li>
                            <li><strong>Angry:</strong> "This is completely unacceptable behavior!"</li>
                        </ul>
                        
                        <h3>Music Examples:</h3>
                        <ul>
                            <li><strong>Happy:</strong> "happy upbeat music with cheerful melodies"</li>
                            <li><strong>Sad:</strong> "sad melancholic melody with slow tempo"</li>
                            <li><strong>Energetic:</strong> "energetic electronic dance music with fast beats"</li>
                            <li><strong>Calm:</strong> "calm ambient sounds for relaxation"</li>
                        </ul>
                    </div>
                """)
            
            # Event handlers
            speech_button.click(
                fn=self.generate_speech,
                inputs=[speech_text, emotion_dropdown, model_dropdown],
                outputs=[speech_output, speech_status]
            )
            
            music_button.click(
                fn=self.generate_music,
                inputs=[music_description, duration_slider],
                outputs=[music_output, music_status]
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
