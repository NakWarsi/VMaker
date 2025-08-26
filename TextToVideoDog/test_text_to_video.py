#!/usr/bin/env python3
"""
Unit tests for TextToVideoGenerator
"""

import unittest
import os
import tempfile
import shutil
from unittest.mock import Mock, patch, MagicMock
import numpy as np
from PIL import Image

# Import the module to test
from text_to_video import TextToVideoGenerator

class TestTextToVideoGenerator(unittest.TestCase):
    """Test cases for TextToVideoGenerator"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
        self.test_prompt = "A cat walking in a garden"
        self.test_output_path = os.path.join(self.temp_dir, "test_video.mp4")
        
        # Mock the pipeline to avoid loading actual models
        self.patcher = patch('text_to_video.DiffusionPipeline.from_pretrained')
        self.mock_pipeline_class = self.patcher.start()
        
        # Create a mock pipeline
        self.mock_pipeline = Mock()
        self.mock_pipeline_class.return_value = self.mock_pipeline
        
        # Mock video frames
        self.mock_frames = [Image.new('RGB', (256, 256), color='red') for _ in range(16)]
        self.mock_pipeline.return_value.frames = [self.mock_frames]
        
        # Initialize generator
        self.generator = TextToVideoGenerator()
    
    def tearDown(self):
        """Clean up test fixtures"""
        self.patcher.stop()
        shutil.rmtree(self.temp_dir, ignore_errors=True)
    
    def test_initialization(self):
        """Test generator initialization"""
        self.assertIsNotNone(self.generator)
        self.assertEqual(self.generator.model_name, "damo-vilab/text-to-video-ms-1.7b")
        self.assertIsNotNone(self.generator.pipeline)
    
    def test_generate_video_basic(self):
        """Test basic video generation"""
        with patch.object(self.generator, '_save_video_frames') as mock_save:
            result = self.generator.generate_video(
                prompt=self.test_prompt,
                output_path=self.test_output_path
            )
            
            self.assertEqual(result, self.test_output_path)
            mock_save.assert_called_once()
    
    def test_generate_video_with_style(self):
        """Test video generation with style"""
        with patch.object(self.generator, 'generate_video') as mock_generate:
            mock_generate.return_value = self.test_output_path
            
            result = self.generator.generate_video_with_style(
                prompt=self.test_prompt,
                style="artistic",
                output_path=self.test_output_path
            )
            
            self.assertEqual(result, self.test_output_path)
            mock_generate.assert_called_once()
            
            # Check that style modifier was added
            call_args = mock_generate.call_args
            actual_prompt = call_args[1]['prompt']
            self.assertIn("artistic", actual_prompt)
            self.assertIn("oil painting", actual_prompt)
    
    def test_generate_video_with_style_realistic(self):
        """Test realistic style (should not add modifiers)"""
        with patch.object(self.generator, 'generate_video') as mock_generate:
            mock_generate.return_value = self.test_output_path
            
            result = self.generator.generate_video_with_style(
                prompt=self.test_prompt,
                style="realistic",
                output_path=self.test_output_path
            )
            
            self.assertEqual(result, self.test_output_path)
            mock_generate.assert_called_once()
            
            # Check that no style modifier was added for realistic
            call_args = mock_generate.call_args
            actual_prompt = call_args[1]['prompt']
            self.assertEqual(actual_prompt, self.test_prompt)
    
    def test_generate_video_variations(self):
        """Test video variations generation"""
        # Create a mock base video
        base_video_path = os.path.join(self.temp_dir, "base_video.mp4")
        with open(base_video_path, 'w') as f:
            f.write("mock video content")
        
        with patch.object(self.generator, '_load_video_frames') as mock_load:
            mock_load.return_value = self.mock_frames
            
            with patch.object(self.generator, '_save_video_frames') as mock_save:
                variations = self.generator.generate_video_variations(
                    base_video_path=base_video_path,
                    output_dir=os.path.join(self.temp_dir, "variations"),
                    num_variations=2
                )
                
                self.assertEqual(len(variations), 2)
                mock_load.assert_called_once_with(base_video_path)
                self.assertEqual(mock_save.call_count, 2)
    
    def test_analyze_video(self):
        """Test video analysis"""
        # Create a mock video file
        video_path = os.path.join(self.temp_dir, "test_video.mp4")
        with open(video_path, 'w') as f:
            f.write("mock video content")
        
        with patch('text_to_video.VideoFileClip') as mock_video_class:
            mock_video = Mock()
            mock_video_class.return_value = mock_video
            
            # Mock video properties
            mock_video.duration = 2.0
            mock_video.fps = 8.0
            mock_video.size = (256, 256)
            mock_video.get_frame.return_value = np.random.randint(0, 255, (256, 256, 3), dtype=np.uint8)
            
            analysis = self.generator.analyze_video(video_path)
            
            self.assertEqual(analysis['duration'], 2.0)
            self.assertEqual(analysis['fps'], 8.0)
            self.assertEqual(analysis['width'], 256)
            self.assertEqual(analysis['height'], 256)
            self.assertEqual(analysis['num_frames'], 16)
            self.assertIn('brightness', analysis)
            self.assertIn('contrast', analysis)
    
    def test_create_video_grid(self):
        """Test video grid creation"""
        # Create mock video files
        video_paths = []
        for i in range(4):
            video_path = os.path.join(self.temp_dir, f"video_{i}.mp4")
            with open(video_path, 'w') as f:
                f.write(f"mock video content {i}")
            video_paths.append(video_path)
        
        with patch('text_to_video.VideoFileClip') as mock_video_class:
            mock_video = Mock()
            mock_video_class.return_value = mock_video
            mock_video.duration = 1.0
            mock_video.get_frame.return_value = np.random.randint(0, 255, (256, 256, 3), dtype=np.uint8)
            
            with patch('text_to_video.mp.VideoClip') as mock_grid_class:
                mock_grid = Mock()
                mock_grid_class.return_value = mock_grid
                
                result = self.generator.create_video_grid(
                    video_paths=video_paths,
                    output_path=os.path.join(self.temp_dir, "grid.mp4"),
                    grid_size=(2, 2)
                )
                
                self.assertIsNotNone(result)
                mock_grid.write_videofile.assert_called_once()
    
    def test_add_audio_to_video(self):
        """Test adding audio to video"""
        video_path = os.path.join(self.temp_dir, "video.mp4")
        audio_path = os.path.join(self.temp_dir, "audio.wav")
        
        # Create mock files
        for path in [video_path, audio_path]:
            with open(path, 'w') as f:
                f.write("mock content")
        
        with patch('text_to_video.VideoFileClip') as mock_video_class:
            with patch('text_to_video.AudioFileClip') as mock_audio_class:
                mock_video = Mock()
                mock_audio = Mock()
                mock_video_class.return_value = mock_video
                mock_audio_class.return_value = mock_audio
                
                mock_video.duration = 2.0
                mock_audio.set_duration.return_value = mock_audio
                mock_video.set_audio.return_value = mock_video
                
                result = self.generator.add_audio_to_video(
                    video_path=video_path,
                    audio_path=audio_path
                )
                
                self.assertIsNotNone(result)
                mock_video.write_videofile.assert_called_once()
    
    def test_save_video_frames(self):
        """Test video frame saving"""
        frames = [Image.new('RGB', (256, 256), color='red') for _ in range(8)]
        
        with patch('text_to_video.imageio.mimsave') as mock_mimsave:
            self.generator._save_video_frames(frames, self.test_output_path, fps=8)
            mock_mimsave.assert_called_once_with(self.test_output_path, frames, fps=8)
    
    def test_load_video_frames(self):
        """Test video frame loading"""
        video_path = os.path.join(self.temp_dir, "test_video.mp4")
        with open(video_path, 'w') as f:
            f.write("mock video content")
        
        with patch('text_to_video.VideoFileClip') as mock_video_class:
            mock_video = Mock()
            mock_video_class.return_value = mock_video
            
            # Mock frame iteration
            mock_frames = [np.random.randint(0, 255, (256, 256, 3), dtype=np.uint8) for _ in range(8)]
            mock_video.iter_frames.return_value = mock_frames
            
            frames = self.generator._load_video_frames(video_path)
            
            self.assertEqual(len(frames), 8)
            self.assertTrue(all(isinstance(frame, Image.Image) for frame in frames))
    
    def test_error_handling_empty_prompt(self):
        """Test error handling for empty prompt"""
        with self.assertRaises(Exception):
            self.generator.generate_video(prompt="", output_path=self.test_output_path)
    
    def test_error_handling_invalid_style(self):
        """Test error handling for invalid style"""
        with patch.object(self.generator, 'generate_video') as mock_generate:
            mock_generate.return_value = self.test_output_path
            
            # Should not raise error, just use default style
            result = self.generator.generate_video_with_style(
                prompt=self.test_prompt,
                style="invalid_style",
                output_path=self.test_output_path
            )
            
            self.assertEqual(result, self.test_output_path)
    
    def test_style_modifiers(self):
        """Test that style modifiers are correctly applied"""
        styles_and_modifiers = {
            "realistic": "realistic, highly detailed, professional cinematography",
            "artistic": "artistic, oil painting style, masterpiece, detailed",
            "cartoon": "cartoon style, animated, colorful, simple",
            "anime": "anime style, manga, Japanese animation, detailed",
            "cinematic": "cinematic, movie quality, professional lighting, detailed"
        }
        
        for style, expected_modifier in styles_and_modifiers.items():
            with patch.object(self.generator, 'generate_video') as mock_generate:
                mock_generate.return_value = self.test_output_path
                
                self.generator.generate_video_with_style(
                    prompt=self.test_prompt,
                    style=style,
                    output_path=self.test_output_path
                )
                
                call_args = mock_generate.call_args
                actual_prompt = call_args[1]['prompt']
                
                if style == "realistic":
                    # Realistic should not add modifiers
                    self.assertEqual(actual_prompt, self.test_prompt)
                else:
                    # Other styles should add modifiers
                    self.assertIn(expected_modifier, actual_prompt)
    
    def test_parameter_validation(self):
        """Test parameter validation"""
        # Test invalid frame count
        with self.assertRaises(Exception):
            self.generator.generate_video(
                prompt=self.test_prompt,
                output_path=self.test_output_path,
                num_frames=0  # Invalid
            )
        
        # Test invalid FPS
        with self.assertRaises(Exception):
            self.generator.generate_video(
                prompt=self.test_prompt,
                output_path=self.test_output_path,
                fps=0  # Invalid
            )
    
    def test_seed_reproducibility(self):
        """Test seed reproducibility"""
        with patch.object(self.generator, '_save_video_frames') as mock_save:
            # Generate with seed
            self.generator.generate_video(
                prompt=self.test_prompt,
                output_path=self.test_output_path,
                seed=42
            )
            
            # Check that generator was called with seed
            call_args = self.mock_pipeline.call_args
            generator_arg = call_args[1].get('generator')
            self.assertIsNotNone(generator_arg)

def _validate_video_file(file_path):
    """Helper function to validate generated video file"""
    if not os.path.exists(file_path):
        return False, "File does not exist"
    
    file_size = os.path.getsize(file_path)
    if file_size == 0:
        return False, "File is empty"
    
    if file_size < 1000:  # Less than 1KB
        return False, "File too small to be a valid video"
    
    return True, f"Valid video file ({file_size} bytes)"

if __name__ == '__main__':
    unittest.main()
