#!/usr/bin/env python3
"""
Unit Tests for TextToImageDog
Tests text-to-image generation functionality with image output validation
"""

import unittest
import os
import tempfile
import numpy as np
from PIL import Image
from pathlib import Path
import logging

# Import the main classes
from text_to_image import TextToImageGenerator

# Configure logging for tests
logging.basicConfig(level=logging.WARNING)  # Reduce noise during tests

class TestTextToImageGenerator(unittest.TestCase):
    """Test cases for TextToImageGenerator class"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
        self.generator = None  # Will be initialized in specific tests
        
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
    
    def _validate_image_file(self, image_path, expected_width=None, expected_height=None):
        """
        Validate that an image file exists and has proper properties
        
        Args:
            image_path (str): Path to the image file
            expected_width (int): Expected width in pixels (optional)
            expected_height (int): Expected height in pixels (optional)
        """
        # Check if file exists
        self.assertTrue(os.path.exists(image_path), f"Image file {image_path} does not exist")
        
        # Check if file is not empty
        file_size = os.path.getsize(image_path)
        self.assertGreater(file_size, 0, f"Image file {image_path} is empty")
        
        # Load and validate image properties
        try:
            image = Image.open(image_path)
            
            # Check dimensions
            width, height = image.size
            self.assertGreater(width, 0, "Image width must be positive")
            self.assertGreater(height, 0, "Image height must be positive")
            
            if expected_width:
                self.assertEqual(width, expected_width, f"Width {width} doesn't match expected {expected_width}")
            
            if expected_height:
                self.assertEqual(height, expected_height, f"Height {height} doesn't match expected {expected_height}")
            
            # Check image mode
            self.assertIn(image.mode, ['RGB', 'RGBA'], f"Unexpected image mode: {image.mode}")
            
            # Convert to numpy for analysis
            img_array = np.array(image)
            
            # Check that image is not all zeros or all same color
            if len(img_array.shape) == 3:
                # Color image
                self.assertGreater(np.std(img_array), 0, "Image appears to be a solid color")
            else:
                # Grayscale image
                self.assertGreater(np.std(img_array), 0, "Image appears to be a solid color")
            
            return image, width, height
            
        except Exception as e:
            self.fail(f"Failed to load image file {image_path}: {e}")

class TestImageGeneration(TestTextToImageGenerator):
    """Test cases for image generation functionality"""
    
    def test_basic_image_generation(self):
        """Test basic text-to-image generation"""
        # Skip if no GPU available (to avoid long CPU generation)
        try:
            import torch
            if not torch.cuda.is_available():
                self.skipTest("CUDA not available, skipping image generation test")
        except ImportError:
            self.skipTest("PyTorch not available")
        
        text = "A simple red circle on white background"
        output_path = os.path.join(self.temp_dir, "test_image.png")
        
        # Initialize generator
        self.generator = TextToImageGenerator()
        
        # Generate image
        result_path = self.generator.generate_image(text, output_path, width=256, height=256, num_inference_steps=10)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        self._validate_image_file(result_path, expected_width=256, expected_height=256)
    
    def test_image_with_style(self):
        """Test image generation with different styles"""
        # Skip if no GPU available
        try:
            import torch
            if not torch.cuda.is_available():
                self.skipTest("CUDA not available, skipping image generation test")
        except ImportError:
            self.skipTest("PyTorch not available")
        
        text = "A beautiful landscape"
        styles = ["realistic", "artistic", "cartoon", "anime", "photographic"]
        
        # Initialize generator
        self.generator = TextToImageGenerator()
        
        for style in styles:
            with self.subTest(style=style):
                output_path = os.path.join(self.temp_dir, f"test_image_{style}.png")
                
                # Generate image with style
                result_path = self.generator.generate_image_with_style(
                    text, style, output_path, 256, 256, 10, 7.5
                )
                
                # Validate output
                self.assertEqual(result_path, output_path)
                self._validate_image_file(result_path, expected_width=256, expected_height=256)
    
    def test_image_with_empty_prompt(self):
        """Test image generation with empty prompt"""
        output_path = os.path.join(self.temp_dir, "test_empty.png")
        
        # Initialize generator
        self.generator = TextToImageGenerator()
        
        with self.assertRaises(Exception):
            self.generator.generate_image("", output_path)
    
    def test_image_with_long_prompt(self):
        """Test image generation with longer prompt"""
        # Skip if no GPU available
        try:
            import torch
            if not torch.cuda.is_available():
                self.skipTest("CUDA not available, skipping image generation test")
        except ImportError:
            self.skipTest("PyTorch not available")
        
        text = "A very detailed and complex scene with many elements including mountains, rivers, forests, animals, and a beautiful sunset in the background with dramatic lighting and atmospheric effects"
        output_path = os.path.join(self.temp_dir, "test_long_prompt.png")
        
        # Initialize generator
        self.generator = TextToImageGenerator()
        
        # Generate image
        result_path = self.generator.generate_image(text, output_path, width=256, height=256, num_inference_steps=10)
        
        # Validate output
        self.assertEqual(result_path, output_path)
        self._validate_image_file(result_path, expected_width=256, expected_height=256)

class TestImageAnalysis(TestTextToImageGenerator):
    """Test cases for image analysis functionality"""
    
    def test_image_analysis(self):
        """Test image analysis functionality"""
        # Create a test image
        test_image_path = os.path.join(self.temp_dir, "test_analysis.png")
        test_image = Image.new('RGB', (100, 100), color='red')
        test_image.save(test_image_path)
        
        # Initialize generator
        self.generator = TextToImageGenerator()
        
        # Analyze the image
        analysis = self.generator.analyze_image(test_image_path)
        
        # Validate analysis results
        self.assertIsInstance(analysis, dict)
        self.assertIn('width', analysis)
        self.assertIn('height', analysis)
        self.assertIn('mode', analysis)
        self.assertIn('mean_color', analysis)
        self.assertIn('std_color', analysis)
        self.assertIn('brightness', analysis)
        self.assertIn('contrast', analysis)
        
        self.assertEqual(analysis['width'], 100)
        self.assertEqual(analysis['height'], 100)
        self.assertEqual(analysis['mode'], 'RGB')
        self.assertGreater(analysis['brightness'], 0)
        self.assertGreater(analysis['contrast'], 0)

class TestImageGrid(TestTextToImageGenerator):
    """Test cases for image grid creation"""
    
    def test_image_grid_creation(self):
        """Test creating image grid"""
        # Create test images
        test_images = []
        for i in range(4):
            image_path = os.path.join(self.temp_dir, f"test_grid_{i}.png")
            test_image = Image.new('RGB', (50, 50), color=(i*50, 100, 150))
            test_image.save(image_path)
            test_images.append(image_path)
        
        # Initialize generator
        self.generator = TextToImageGenerator()
        
        # Create grid
        grid_path = os.path.join(self.temp_dir, "test_grid.png")
        result_path = self.generator.create_image_grid(
            test_images, grid_path, grid_size=(2, 2), image_size=(50, 50)
        )
        
        # Validate grid
        self.assertEqual(result_path, grid_path)
        self._validate_image_file(result_path, expected_width=100, expected_height=100)

class TestErrorHandling(TestTextToImageGenerator):
    """Test cases for error handling"""
    
    def test_invalid_output_path(self):
        """Test handling of invalid output paths"""
        text = "Test prompt"
        invalid_path = "/invalid/path/test.png"  # Invalid path
        
        # Initialize generator
        self.generator = TextToImageGenerator()
        
        with self.assertRaises(Exception):
            self.generator.generate_image(text, invalid_path)
    
    def test_invalid_dimensions(self):
        """Test handling of invalid dimensions"""
        text = "Test prompt"
        output_path = os.path.join(self.temp_dir, "test_invalid_dimensions.png")
        
        # Initialize generator
        self.generator = TextToImageGenerator()
        
        # Test negative dimensions
        with self.assertRaises(Exception):
            self.generator.generate_image(text, output_path, width=-1, height=512)
        
        with self.assertRaises(Exception):
            self.generator.generate_image(text, output_path, width=512, height=-1)

def run_quick_test():
    """Run a quick test to verify the system is working"""
    print("🎨 Running Quick Test for TextToImageDog...")
    
    # Create temporary directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Initialize generator
        generator = TextToImageGenerator()
        print("✅ Generator initialized successfully")
        
        # Test image generation (skip if no GPU)
        try:
            import torch
            if torch.cuda.is_available():
                # Test basic image generation
                text = "A simple red square"
                output_path = os.path.join(temp_dir, "quick_test_image.png")
                
                result_path = generator.generate_image(text, output_path, width=256, height=256, num_inference_steps=10)
                print(f"✅ Image generated: {result_path}")
                
                # Validate file
                if os.path.exists(result_path) and os.path.getsize(result_path) > 0:
                    print("✅ Image file is valid")
                else:
                    print("❌ Image file is invalid")
            else:
                print("⚠️  CUDA not available, skipping image generation test")
                
        except ImportError:
            print("⚠️  PyTorch not available, skipping image generation test")
        
        # Test image analysis
        try:
            # Create a test image for analysis
            test_image_path = os.path.join(temp_dir, "test_analysis.png")
            test_image = Image.new('RGB', (100, 100), color='blue')
            test_image.save(test_image_path)
            
            analysis = generator.analyze_image(test_image_path)
            print(f"✅ Image analysis working: {analysis['width']}x{analysis['height']}")
            
        except Exception as e:
            print(f"❌ Image analysis failed: {e}")
        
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
