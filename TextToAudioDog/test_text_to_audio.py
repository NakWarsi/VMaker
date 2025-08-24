#!/usr/bin/env python3
"""
Unit Tests for TextToAudioDog
Tests text-to-speech and music generation functionality with audio output validation
"""

import unittest
import os
import tempfile
import numpy as np
import soundfile as sf
import librosa
from pathlib import Path
import logging

# Import the main classes
from text_to_audio import TextToAudioGenerator

# Configure logging for tests
logging.basicConfig(level=logging.WARNING)  # Reduce noise during tests

class TestTextToAudioGenerator(unittest.TestCase):
    """Test cases for TextToAudioGenerator class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
        self.generator = TextToAudioGenerator()
        
    def tearDown(self):
        """Clean up test fixtures"""
        # Clean up temporary files
        for file in os.listdir(self.temp_dir):
            file_path = os.path.join(self.temp_dir, file)
            try:
                if os.path.isfile(file_path):
                    os.unlink(file_path)
            except Exception as e:
                print(f"Error deleting {file_path}: {e}")
        
        try:
            os.rmdir(self.temp_dir)
        except Exception as e:
            print(f"Error deleting temp directory: {e}")
    
    def _validate_audio_file(self, audio_path, expected_duration=None, min_duration=0.1):
        """
        Validate that an audio file exists and has proper properties
        
        Args:
            audio_path (str): Path to the audio file
            expected_duration (float): Expected duration in seconds (optional)
            min_duration (float): Minimum acceptable duration in seconds
        """
        # Check if file exists
        self.assertTrue(os.path.exists(audio_path), f"Audio file {audio_path} does not exist")
        
        # Check if file is not empty
        file_size = os.path.getsize(audio_path)
        self.assertGreater(file_size, 0, f"Audio file {audio_path} is empty")
        
        # Load and validate audio properties
        try:
            audio, sr = librosa.load(audio_path)
            
            # Check sample rate
            self.assertGreater(sr, 0, "Sample rate must be positive")
            
            # Check duration
            duration = len(audio) / sr
            self.assertGreater(duration, min_duration, f"Audio duration {duration}s is too short (min: {min_duration}s)")
            
            if expected_duration:
                # Allow some tolerance for duration
                tolerance = 0.5  # 0.5 seconds tolerance
                self.assertAlmostEqual(duration, expected_duration, delta=tolerance, 
                                     msg=f"Duration {duration}s doesn't match expected {expected_duration}s")
            
            # Check audio content (should not be all zeros)
            self.assertGreater(np.max(np.abs(audio)), 0, "Audio contains only silence")
            
            # Check for reasonable amplitude
            rms = np.sqrt(np.mean(audio**2))
            self.assertGreater(rms, 0.001, "Audio RMS energy is too low")
            
            return audio, sr, duration
            
        except Exception as e:
            self.fail(f"Failed to load audio file {audio_path}: {e}")

class TestSpeechGeneration(TestTextToAudioGenerator):
    """Test cases for speech generation functionality"""
    
    def test_basic_speech_generation(self):
        """Test basic text-to-speech generation"""
        text = "Hello, this is a test of the speech generation system."
        output_path = os.path.join(self.temp_dir, "test_speech.wav")
        
        # Generate speech
        result_path = self.generator.generate_speech(text, output_path)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        self._validate_audio_file(result_path, min_duration=1.0)
    
    def test_speech_with_emotion(self):
        """Test speech generation with different emotions"""
        text = "This is a test message."
        emotions = ["neutral", "happy", "sad", "angry"]
        
        for emotion in emotions:
            with self.subTest(emotion=emotion):
                output_path = os.path.join(self.temp_dir, f"test_speech_{emotion}.wav")
                
                # Generate speech with emotion
                result_path = self.generator.generate_audio_with_emotion(text, emotion, output_path)
                
                # Validate output
                self.assertEqual(result_path, output_path)
                audio, sr, duration = self._validate_audio_file(result_path, min_duration=1.0)
                
                # Basic emotion-specific checks (if we had more sophisticated analysis)
                self.assertGreater(duration, 0.5, f"Speech with {emotion} emotion is too short")
    
    def test_speech_with_empty_text(self):
        """Test speech generation with empty text"""
        output_path = os.path.join(self.temp_dir, "test_empty.wav")
        
        with self.assertRaises(Exception):
            self.generator.generate_speech("", output_path)
    
    def test_speech_with_long_text(self):
        """Test speech generation with longer text"""
        text = "This is a longer test message that should generate a longer audio file. " * 5
        output_path = os.path.join(self.temp_dir, "test_long_speech.wav")
        
        # Generate speech
        result_path = self.generator.generate_speech(text, output_path)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        audio, sr, duration = self._validate_audio_file(result_path, min_duration=3.0)
        
        # Longer text should produce longer audio
        self.assertGreater(duration, 2.0, "Long text should produce longer audio")

class TestMusicGeneration(TestTextToAudioGenerator):
    """Test cases for music generation functionality"""
    
    def test_happy_music_generation(self):
        """Test music generation with happy mood"""
        text = "happy upbeat music with cheerful melodies"
        output_path = os.path.join(self.temp_dir, "test_happy_music.wav")
        duration = 5
        
        # Generate music
        result_path = self.generator.generate_music_from_text(text, output_path, duration)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        audio, sr, actual_duration = self._validate_audio_file(result_path, expected_duration=duration)
        
        # Check that it's actually music (not speech)
        # Music should have more variation in frequency content
        spectral_centroid = np.mean(librosa.feature.spectral_centroid(y=audio, sr=sr))
        self.assertGreater(spectral_centroid, 500, "Generated audio doesn't seem like music")
    
    def test_sad_music_generation(self):
        """Test music generation with sad mood"""
        text = "sad melancholic melody with slow tempo"
        output_path = os.path.join(self.temp_dir, "test_sad_music.wav")
        duration = 8
        
        # Generate music
        result_path = self.generator.generate_music_from_text(text, output_path, duration)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        audio, sr, actual_duration = self._validate_audio_file(result_path, expected_duration=duration)
    
    def test_energetic_music_generation(self):
        """Test music generation with energetic mood"""
        text = "energetic electronic dance music with fast beats"
        output_path = os.path.join(self.temp_dir, "test_energetic_music.wav")
        duration = 10
        
        # Generate music
        result_path = self.generator.generate_music_from_text(text, output_path, duration)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        audio, sr, actual_duration = self._validate_audio_file(result_path, expected_duration=duration)
    
    def test_calm_music_generation(self):
        """Test music generation with calm mood"""
        text = "calm ambient sounds for relaxation"
        output_path = os.path.join(self.temp_dir, "test_calm_music.wav")
        duration = 12
        
        # Generate music
        result_path = self.generator.generate_music_from_text(text, output_path, duration)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        audio, sr, actual_duration = self._validate_audio_file(result_path, expected_duration=duration)
    
    def test_neutral_music_generation(self):
        """Test music generation with neutral mood"""
        text = "background music for general use"
        output_path = os.path.join(self.temp_dir, "test_neutral_music.wav")
        duration = 6
        
        # Generate music
        result_path = self.generator.generate_music_from_text(text, output_path, duration)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        audio, sr, actual_duration = self._validate_audio_file(result_path, expected_duration=duration)
    
    def test_music_with_different_durations(self):
        """Test music generation with different durations"""
        text = "test music"
        durations = [3, 5, 10, 15]
        
        for duration in durations:
            with self.subTest(duration=duration):
                output_path = os.path.join(self.temp_dir, f"test_music_{duration}s.wav")
                
                # Generate music
                result_path = self.generator.generate_music_from_text(text, output_path, duration)
                
                # Validate output
                self.assertEqual(result_path, output_path)
                self._validate_audio_file(result_path, expected_duration=duration)

class TestAudioAnalysis(TestTextToAudioGenerator):
    """Test cases for audio analysis functionality"""
    
    def test_audio_analysis(self):
        """Test audio analysis functionality"""
        # First generate some audio
        text = "Test audio for analysis"
        output_path = os.path.join(self.temp_dir, "test_analysis.wav")
        
        self.generator.generate_speech(text, output_path)
        
        # Analyze the audio
        analysis = self.generator.analyze_audio(output_path)
        
        # Validate analysis results
        self.assertIsInstance(analysis, dict)
        self.assertIn('duration', analysis)
        self.assertIn('rms_energy', analysis)
        self.assertIn('spectral_centroid', analysis)
        
        self.assertGreater(analysis['duration'], 0)
        self.assertGreater(analysis['rms_energy'], 0)
        self.assertGreater(analysis['spectral_centroid'], 0)

class TestIntegration(TestTextToAudioGenerator):
    """Integration tests for the complete system"""
    
    def test_full_workflow(self):
        """Test complete workflow: speech -> music -> analysis"""
        # Test speech generation
        speech_text = "This is a comprehensive test of the audio generation system."
        speech_path = os.path.join(self.temp_dir, "workflow_speech.wav")
        
        speech_result = self.generator.generate_speech(speech_text, speech_path)
        self._validate_audio_file(speech_result)
        
        # Test music generation
        music_text = "happy background music for testing"
        music_path = os.path.join(self.temp_dir, "workflow_music.wav")
        
        music_result = self.generator.generate_music_from_text(music_text, music_path, 7)
        self._validate_audio_file(music_result, expected_duration=7)
        
        # Test audio analysis
        speech_analysis = self.generator.analyze_audio(speech_result)
        music_analysis = self.generator.analyze_audio(music_result)
        
        # Both should have valid analysis results
        self.assertIsInstance(speech_analysis, dict)
        self.assertIsInstance(music_analysis, dict)
    
    def test_batch_generation(self):
        """Test generating multiple audio files"""
        texts = [
            "First test message",
            "Second test message", 
            "Third test message"
        ]
        
        results = []
        for i, text in enumerate(texts):
            output_path = os.path.join(self.temp_dir, f"batch_speech_{i}.wav")
            result = self.generator.generate_speech(text, output_path)
            results.append(result)
            self._validate_audio_file(result)
        
        # All files should be different
        file_sizes = [os.path.getsize(result) for result in results]
        self.assertEqual(len(set(file_sizes)), len(file_sizes), "All generated files should be different")

class TestErrorHandling(TestTextToAudioGenerator):
    """Test cases for error handling"""
    
    def test_invalid_output_path(self):
        """Test handling of invalid output paths"""
        text = "Test message"
        invalid_path = "/invalid/path/test.wav"  # Invalid path
        
        with self.assertRaises(Exception):
            self.generator.generate_speech(text, invalid_path)
    
    def test_invalid_duration(self):
        """Test handling of invalid duration values"""
        text = "Test music"
        output_path = os.path.join(self.temp_dir, "test_invalid_duration.wav")
        
        # Test negative duration
        with self.assertRaises(Exception):
            self.generator.generate_music_from_text(text, output_path, -1)
        
        # Test zero duration
        with self.assertRaises(Exception):
            self.generator.generate_music_from_text(text, output_path, 0)

def run_quick_test():
    """Run a quick test to verify the system is working"""
    print("🎵 Running Quick Test for TextToAudioDog...")
    
    # Create temporary directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Initialize generator
        generator = TextToAudioGenerator()
        print("✅ Generator initialized successfully")
        
        # Test speech generation
        speech_text = "Hello, this is a quick test of the speech generation system."
        speech_path = os.path.join(temp_dir, "quick_test_speech.wav")
        
        speech_result = generator.generate_speech(speech_text, speech_path)
        print(f"✅ Speech generated: {speech_result}")
        
        # Test music generation
        music_text = "happy upbeat test music"
        music_path = os.path.join(temp_dir, "quick_test_music.wav")
        
        music_result = generator.generate_music_from_text(music_text, music_path, 5)
        print(f"✅ Music generated: {music_result}")
        
        # Validate files
        if os.path.exists(speech_result) and os.path.getsize(speech_result) > 0:
            print("✅ Speech file is valid")
        else:
            print("❌ Speech file is invalid")
            
        if os.path.exists(music_result) and os.path.getsize(music_result) > 0:
            print("✅ Music file is valid")
        else:
            print("❌ Music file is invalid")
        
        print("🎉 Quick test completed successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Quick test failed: {e}")
        return False
        
    finally:
        # Clean up
        for file in os.listdir(temp_dir):
            try:
                os.remove(os.path.join(temp_dir, file))
            except:
                pass
        try:
            os.rmdir(temp_dir)
        except:
            pass

if __name__ == "__main__":
    # Run quick test first
    if run_quick_test():
        print("\n" + "="*50)
        print("Running full test suite...")
        print("="*50)
        
        # Run the full test suite
        unittest.main(verbosity=2)
    else:
        print("Quick test failed, skipping full test suite")
        exit(1)
