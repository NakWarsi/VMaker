#!/usr/bin/env python3
"""
Text-to-Audio Generation Script
Uses open-source AI models to convert text input to audio output
"""

import os
import torch
import torchaudio
import numpy as np
import soundfile as sf
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline
import librosa
import matplotlib.pyplot as plt
from tqdm import tqdm
import argparse
import logging
from datetime import datetime
import random
import math

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TextToAudioGenerator:
    def __init__(self, model_name="facebook/mms-tts-eng", device=None):
        """
        Initialize the Text-to-Audio generator
        
        Args:
            model_name (str): Name of the TTS model to use
            device (str): Device to run the model on ('cuda', 'cpu', or None for auto)
        """
        self.model_name = model_name
        self.device = device if device else ("cuda" if torch.cuda.is_available() else "cpu")
        
        logger.info(f"Initializing Text-to-Audio generator with model: {model_name}")
        logger.info(f"Using device: {self.device}")
        
        self._load_models()
    
    def _load_models(self):
        """Load the necessary models"""
        try:
            # Load TTS model
            logger.info("Loading TTS model...")
            self.tts_pipeline = pipeline(
                "text-to-speech",
                model=self.model_name,
                device=self.device
            )
            
            # Initialize basic music generation capabilities
            self.music_gen_available = True
            logger.info("Basic music generation capabilities initialized")
                
        except Exception as e:
            logger.error(f"Error loading models: {e}")
            raise
    
    def generate_speech(self, text, output_path="output_speech.wav", sample_rate=22050):
        """
        Generate speech from text
        
        Args:
            text (str): Input text to convert to speech
            output_path (str): Path to save the output audio file
            sample_rate (int): Sample rate for the output audio
            
        Returns:
            str: Path to the generated audio file
        """
        try:
            logger.info(f"Generating speech for text: {text[:50]}...")
            
            # Generate speech using the TTS pipeline
            audio = self.tts_pipeline(text)
            
            # Convert to numpy array if needed
            if isinstance(audio, dict) and 'audio' in audio:
                audio_array = audio['audio']
            elif isinstance(audio, list):
                audio_array = audio[0]
            else:
                audio_array = audio
            
            # Ensure audio is in the correct format
            if isinstance(audio_array, torch.Tensor):
                audio_array = audio_array.cpu().numpy()
            
            # Ensure audio is 1D
            if audio_array.ndim > 1:
                audio_array = audio_array.flatten()
            
            # Normalize audio (avoid division by zero)
            max_val = np.max(np.abs(audio_array))
            if max_val > 0:
                audio_array = audio_array / max_val
            
            # Save audio file with proper WAV format
            sf.write(output_path, audio_array, sample_rate, format='WAV', subtype='PCM_16')
            
            logger.info(f"Speech generated successfully: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error generating speech: {e}")
            raise
    
    def generate_music_from_text(self, text, output_path="output_music.wav", duration=10):
        """
        Generate music from text description using basic audio synthesis
        
        Args:
            text (str): Text description of the music to generate
            output_path (str): Path to save the output audio file
            duration (int): Duration of the generated music in seconds
            
        Returns:
            str: Path to the generated audio file
        """
        try:
            logger.info(f"Generating music for description: {text}")
            
            # Parse text to determine music characteristics
            text_lower = text.lower()
            
            # Determine mood and style from text
            mood = "neutral"
            if any(word in text_lower for word in ["happy", "joy", "cheerful", "upbeat"]):
                mood = "happy"
            elif any(word in text_lower for word in ["sad", "melancholy", "sorrow", "slow"]):
                mood = "sad"
            elif any(word in text_lower for word in ["energetic", "fast", "dance", "electronic"]):
                mood = "energetic"
            elif any(word in text_lower for word in ["calm", "peaceful", "ambient", "relaxing"]):
                mood = "calm"
            
            # Generate music based on mood
            sample_rate = 22050
            samples = int(duration * sample_rate)
            
            if mood == "happy":
                audio_array = self._generate_happy_music(samples, sample_rate)
            elif mood == "sad":
                audio_array = self._generate_sad_music(samples, sample_rate)
            elif mood == "energetic":
                audio_array = self._generate_energetic_music(samples, sample_rate)
            elif mood == "calm":
                audio_array = self._generate_calm_music(samples, sample_rate)
            else:
                audio_array = self._generate_neutral_music(samples, sample_rate)
            
            # Save audio file with proper WAV format
            sf.write(output_path, audio_array, sample_rate, format='WAV', subtype='PCM_16')
            
            logger.info(f"Music generated successfully: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error generating music: {e}")
            raise
    
    def _generate_happy_music(self, samples, sample_rate):
        """Generate happy, upbeat music"""
        t = np.linspace(0, samples/sample_rate, samples)
        
        # Major scale frequencies (C major)
        frequencies = [261.63, 293.66, 329.63, 349.23, 392.00, 440.00, 493.88, 523.25]
        
        audio = np.zeros(samples)
        
        # Generate melody
        for i in range(0, samples, sample_rate // 2):  # Note every 0.5 seconds
            if i < samples:
                freq = random.choice(frequencies)
                note_duration = min(sample_rate // 2, samples - i)
                note_samples = int(note_duration)
                note_t = np.linspace(0, note_duration/sample_rate, note_samples)
                note = np.sin(2 * np.pi * freq * note_t) * 0.3
                audio[i:i+note_samples] += note
        
        # Add some harmony
        for i in range(0, samples, sample_rate):  # Chord every second
            if i < samples:
                chord_freqs = [frequencies[0], frequencies[2], frequencies[4]]  # C major chord
                chord_duration = min(sample_rate, samples - i)
                chord_samples = int(chord_duration)
                chord_t = np.linspace(0, chord_duration/sample_rate, chord_samples)
                chord = sum(np.sin(2 * np.pi * freq * chord_t) * 0.1 for freq in chord_freqs)
                audio[i:i+chord_samples] += chord
        
        return audio
    
    def _generate_sad_music(self, samples, sample_rate):
        """Generate sad, melancholic music"""
        t = np.linspace(0, samples/sample_rate, samples)
        
        # Minor scale frequencies (A minor)
        frequencies = [220.00, 246.94, 261.63, 293.66, 329.63, 349.23, 392.00, 440.00]
        
        audio = np.zeros(samples)
        
        # Generate slow melody
        for i in range(0, samples, sample_rate):  # Note every second
            if i < samples:
                freq = random.choice(frequencies)
                note_duration = min(sample_rate, samples - i)
                note_samples = int(note_duration)
                note_t = np.linspace(0, note_duration/sample_rate, note_samples)
                note = np.sin(2 * np.pi * freq * note_t) * 0.2
                audio[i:i+note_samples] += note
        
        return audio
    
    def _generate_energetic_music(self, samples, sample_rate):
        """Generate energetic, electronic-style music"""
        t = np.linspace(0, samples/sample_rate, samples)
        
        # Electronic frequencies
        frequencies = [100, 150, 200, 300, 400, 600, 800]
        
        audio = np.zeros(samples)
        
        # Generate bass line
        for i in range(0, samples, sample_rate // 4):  # Beat every 0.25 seconds
            if i < samples:
                freq = random.choice([100, 150, 200])
                beat_duration = min(sample_rate // 4, samples - i)
                beat_samples = int(beat_duration)
                beat_t = np.linspace(0, beat_duration/sample_rate, beat_samples)
                beat = np.sin(2 * np.pi * freq * beat_t) * 0.4
                audio[i:i+beat_samples] += beat
        
        # Add high-frequency elements
        for i in range(0, samples, sample_rate // 8):  # High freq every 0.125 seconds
            if i < samples:
                freq = random.choice([600, 800, 1000])
                element_duration = min(sample_rate // 8, samples - i)
                element_samples = int(element_duration)
                element_t = np.linspace(0, element_duration/sample_rate, element_samples)
                element = np.sin(2 * np.pi * freq * element_t) * 0.1
                audio[i:i+element_samples] += element
        
        return audio
    
    def _generate_calm_music(self, samples, sample_rate):
        """Generate calm, ambient music"""
        t = np.linspace(0, samples/sample_rate, samples)
        
        # Ambient frequencies
        frequencies = [110, 220, 330, 440]
        
        audio = np.zeros(samples)
        
        # Generate long, sustained notes
        for i in range(0, samples, sample_rate * 2):  # Long note every 2 seconds
            if i < samples:
                freq = random.choice(frequencies)
                note_duration = min(sample_rate * 2, samples - i)
                note_samples = int(note_duration)
                note_t = np.linspace(0, note_duration/sample_rate, note_samples)
                note = np.sin(2 * np.pi * freq * note_t) * 0.15
                audio[i:i+note_samples] += note
        
        return audio
    
    def _generate_neutral_music(self, samples, sample_rate):
        """Generate neutral background music"""
        t = np.linspace(0, samples/sample_rate, samples)
        
        # Simple arpeggio
        frequencies = [261.63, 329.63, 392.00, 523.25]  # C major arpeggio
        
        audio = np.zeros(samples)
        
        for i in range(0, samples, sample_rate // 2):  # Note every 0.5 seconds
            if i < samples:
                freq = frequencies[(i // (sample_rate // 2)) % len(frequencies)]
                note_duration = min(sample_rate // 2, samples - i)
                note_samples = int(note_duration)
                note_t = np.linspace(0, note_duration/sample_rate, note_samples)
                note = np.sin(2 * np.pi * freq * note_t) * 0.2
                audio[i:i+note_samples] += note
        
        return audio
    
    def generate_audio_with_emotion(self, text, emotion="neutral", output_path="output_emotional.wav"):
        """
        Generate speech with specific emotion
        
        Args:
            text (str): Input text
            emotion (str): Emotion to apply ('happy', 'sad', 'angry', 'neutral')
            output_path (str): Path to save the output audio file
            
        Returns:
            str: Path to the generated audio file
        """
        try:
            logger.info(f"Generating emotional speech: {emotion}")
            
            # Add emotion context to the text
            emotion_prompts = {
                "happy": f"[HAPPY] {text}",
                "sad": f"[SAD] {text}",
                "angry": f"[ANGRY] {text}",
                "neutral": text
            }
            
            modified_text = emotion_prompts.get(emotion.lower(), text)
            
            return self.generate_speech(modified_text, output_path)
            
        except Exception as e:
            logger.error(f"Error generating emotional speech: {e}")
            raise
    
    def analyze_audio(self, audio_path):
        """
        Analyze generated audio file
        
        Args:
            audio_path (str): Path to the audio file to analyze
        """
        try:
            # Load audio
            audio, sr = librosa.load(audio_path)
            
            # Calculate features
            duration = len(audio) / sr
            rms = np.sqrt(np.mean(audio**2))
            spectral_centroid = np.mean(librosa.feature.spectral_centroid(y=audio, sr=sr))
            
            logger.info(f"Audio Analysis for {audio_path}:")
            logger.info(f"  Duration: {duration:.2f} seconds")
            logger.info(f"  RMS Energy: {rms:.4f}")
            logger.info(f"  Spectral Centroid: {spectral_centroid:.2f}")
            
            return {
                "duration": duration,
                "rms_energy": rms,
                "spectral_centroid": spectral_centroid
            }
            
        except Exception as e:
            logger.error(f"Error analyzing audio: {e}")
            raise

def main():
    parser = argparse.ArgumentParser(description="Text-to-Audio Generation")
    parser.add_argument("--text", type=str, required=True, help="Input text to convert to audio")
    parser.add_argument("--output", type=str, default="output.wav", help="Output audio file path")
    parser.add_argument("--model", type=str, default="facebook/mms-tts-eng", help="TTS model to use")
    parser.add_argument("--emotion", type=str, default="neutral", 
                       choices=["happy", "sad", "angry", "neutral"], help="Emotion for speech")
    parser.add_argument("--generate-music", action="store_true", help="Generate music instead of speech")
    parser.add_argument("--duration", type=int, default=10, help="Duration for music generation")
    parser.add_argument("--analyze", action="store_true", help="Analyze the generated audio")
    
    args = parser.parse_args()
    
    try:
        # Initialize generator
        generator = TextToAudioGenerator(model_name=args.model)
        
        # Generate audio
        if args.generate_music:
            output_path = generator.generate_music_from_text(
                args.text, args.output, args.duration
            )
        else:
            output_path = generator.generate_audio_with_emotion(
                args.text, args.emotion, args.output
            )
        
        # Analyze if requested
        if args.analyze and output_path:
            generator.analyze_audio(output_path)
        
        print(f"Audio generated successfully: {output_path}")
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
