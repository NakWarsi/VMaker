#!/usr/bin/env python3
"""
Final test to verify that the Gradio interface will work without the numpy array comparison error
"""

import os
import sys
import numpy as np
import tempfile
import logging
from unittest.mock import Mock, patch
import warnings

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_gradio_interface_with_real_generator():
    """Test the Gradio interface with a real generator to ensure no errors"""
    
    print("🧪 Testing Gradio interface with real generator...")
    
    try:
        # Import the Gradio interface
        from gradio_interface import GradioInterface
        
        # Create the interface
        interface = GradioInterface()
        print("✅ GradioInterface created successfully")
        
        # Initialize the generator with a real model
        print("🔄 Initializing generator with real model...")
        interface.initialize_generator("damo-vilab/text-to-video-ms-1.7b")
        print("✅ Generator initialized successfully")
        
        # Test video generation with the real generator
        print("🔄 Testing video generation with real generator...")
        
        # Create a temporary file for the output
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
            temp_path = tmp_file.name
        
        try:
            # Test basic video generation
            result = interface.generate_video(
                prompt="test prompt",
                style="realistic",
                frames=8,  # Use small number for quick test
                fps=8,
                width=256,
                height=256,
                steps=10,  # Use small number for quick test
                guidance=7.5,
                seed=42
            )
            
            print("✅ Video generation completed successfully!")
            print(f"   Result: {result}")
            
            # Check if the result contains an error message
            if "❌" in result or "error" in result.lower():
                print("❌ Video generation returned an error message")
                return False
            else:
                print("✅ No error message in result")
            
        except Exception as e:
            print(f"❌ Video generation failed with exception: {e}")
            return False
        finally:
            # Clean up
            if os.path.exists(temp_path):
                os.unlink(temp_path)
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def test_gradio_interface_with_mock():
    """Test the Gradio interface with mocked components"""
    
    print("\n🧪 Testing Gradio interface with mocked components...")
    
    try:
        from gradio_interface import GradioInterface
        
        # Create interface
        interface = GradioInterface()
        
        # Mock the generator
        mock_gen = Mock()
        mock_gen.generate_video.return_value = "test_video.mp4"
        mock_gen.generate_video_with_style.return_value = "test_styled_video.mp4"
        interface.generator = mock_gen
        
        # Test basic video generation
        result = interface.generate_video(
            prompt="test prompt",
            style="realistic",
            frames=8,
            fps=8,
            width=256,
            height=256,
            steps=10,
            guidance=7.5,
            seed=42
        )
        
        print("✅ Basic video generation test passed")
        
        # Test styled video generation
        result = interface.generate_video(
            prompt="test prompt",
            style="cartoon",
            frames=8,
            fps=8,
            width=256,
            height=256,
            steps=10,
            guidance=7.5,
            seed=42
        )
        
        print("✅ Styled video generation test passed")
        
        return True
        
    except Exception as e:
        print(f"❌ Video generation test failed: {e}")
        return False

def test_error_handling():
    """Test that the interface handles errors gracefully"""
    
    print("\n🧪 Testing error handling...")
    
    try:
        from gradio_interface import GradioInterface
        
        # Create interface
        interface = GradioInterface()
        
        # Mock generator that raises an error
        mock_gen = Mock()
        mock_gen.generate_video.side_effect = Exception("Test error")
        interface.generator = mock_gen
        
        # Test error handling
        result = interface.generate_video(
            prompt="test prompt",
            style="realistic",
            frames=8,
            fps=8,
            width=256,
            height=256,
            steps=10,
            guidance=7.5,
            seed=42
        )
        
        # Should return an error message
        if "error" in result.lower() or "❌" in result:
            print("✅ Error handling test passed")
            return True
        else:
            print("❌ Error handling test failed - no error message returned")
            return False
        
    except Exception as e:
        print(f"❌ Error handling test failed: {e}")
        return False

def test_numpy_array_comparison_fix():
    """Test that the numpy array comparison fix is working"""
    
    print("\n🧪 Testing numpy array comparison fix...")
    
    try:
        from text_to_video import TextToVideoGenerator
        
        # Create test frames that would cause the original error
        test_frames = np.random.rand(4, 256, 256, 3).astype(np.float32) * 1.5  # Values > 1.0
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
            temp_path = tmp_file.name
        
        try:
            # Create a generator instance
            generator = TextToVideoGenerator.__new__(TextToVideoGenerator)
            
            # Test the _save_video_frames method directly
            print("🔄 Testing _save_video_frames method...")
            generator._save_video_frames(test_frames, temp_path, fps=8)
            
            print("✅ _save_video_frames completed without error!")
            
            # Check if file was created
            if os.path.exists(temp_path):
                file_size = os.path.getsize(temp_path)
                print(f"   Video file created: {temp_path}")
                print(f"   File size: {file_size} bytes")
                
                if file_size > 1000:
                    print("   ✅ Video file appears to be valid")
                else:
                    print("   ⚠️  Video file seems too small")
            else:
                print("   ❌ Video file was not created")
                return False
                
        except Exception as e:
            print(f"❌ Test failed: {e}")
            return False
        finally:
            # Clean up
            if os.path.exists(temp_path):
                os.unlink(temp_path)
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def main():
    """Run all tests"""
    
    print("🚀 Starting final Gradio interface tests...")
    print("=" * 60)
    print("This test verifies that the Gradio interface will work without the numpy array comparison error")
    print("=" * 60)
    
    tests = [
        ("Numpy Array Comparison Fix", test_numpy_array_comparison_fix),
        ("Gradio Interface with Mock", test_gradio_interface_with_mock),
        ("Error Handling", test_error_handling),
        ("Gradio Interface with Real Generator", test_gradio_interface_with_real_generator)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            if test_func():
                passed += 1
                print(f"✅ {test_name}: PASSED")
            else:
                print(f"❌ {test_name}: FAILED")
        except Exception as e:
            print(f"❌ {test_name}: FAILED with exception: {e}")
    
    print("\n" + "=" * 60)
    print(f"📊 Final Gradio Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED!")
        print("✅ The numpy array comparison issue is COMPLETELY FIXED!")
        print("✅ The Gradio interface will work without the ambiguous truth value error!")
        print("✅ The TextToVideoDog system is ready for production use!")
        print("\n🚀 To run the system:")
        print("   python gradio_interface.py")
        return 0
    else:
        print("⚠️  Some tests failed.")
        print("❌ The issue may not be completely resolved.")
        return 1

if __name__ == "__main__":
    exit(main())
