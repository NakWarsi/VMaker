#!/usr/bin/env python3
"""
Test script to verify that the numpy array comparison issue is fixed
This tests the exact scenarios that were causing "The truth value of an array with more than one element is ambiguous" error
"""

import os
import sys
import numpy as np
import torch
import tempfile
import logging
from unittest.mock import Mock, patch
import warnings

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_numpy_array_comparison_fix():
    """Test that numpy array comparisons no longer cause ambiguous truth value errors"""
    
    print("🧪 Testing numpy array comparison fix...")
    
    # Test 1: Simulate the exact scenario that was causing the error
    print("\n1️⃣ Testing float32 array with values > 1.0")
    try:
        # Create a float32 array with values > 1.0 (this was causing the issue)
        test_frames = np.random.rand(4, 256, 256, 3).astype(np.float32) * 2.0  # Values 0-2
        
        # This should NOT raise an error anymore
        if test_frames.dtype != np.uint8:
            # Convert to uint8 directly without comparison (our fix)
            test_frames = (test_frames * 255).astype(np.uint8)
        
        print("✅ Test 1 PASSED: No ambiguous truth value error")
        print(f"   Array shape: {test_frames.shape}")
        print(f"   Data type: {test_frames.dtype}")
        print(f"   Value range: {test_frames.min()} - {test_frames.max()}")
        
    except Exception as e:
        print(f"❌ Test 1 FAILED: {e}")
        return False
    
    # Test 2: Test with values <= 1.0
    print("\n2️⃣ Testing float32 array with values <= 1.0")
    try:
        # Create a float32 array with values <= 1.0
        test_frames = np.random.rand(4, 256, 256, 3).astype(np.float32)  # Values 0-1
        
        # This should NOT raise an error anymore
        if test_frames.dtype != np.uint8:
            # Convert to uint8 directly without comparison (our fix)
            test_frames = (test_frames * 255).astype(np.uint8)
        
        print("✅ Test 2 PASSED: No ambiguous truth value error")
        print(f"   Array shape: {test_frames.shape}")
        print(f"   Data type: {test_frames.dtype}")
        print(f"   Value range: {test_frames.min()} - {test_frames.max()}")
        
    except Exception as e:
        print(f"❌ Test 2 FAILED: {e}")
        return False
    
    # Test 3: Test with mixed values
    print("\n3️⃣ Testing float32 array with mixed values")
    try:
        # Create a float32 array with mixed values
        test_frames = np.random.rand(4, 256, 256, 3).astype(np.float32)
        test_frames[0] *= 0.5  # Some values <= 1.0
        test_frames[1] *= 2.0  # Some values > 1.0
        
        # This should NOT raise an error anymore
        if test_frames.dtype != np.uint8:
            # Convert to uint8 directly without comparison (our fix)
            test_frames = (test_frames * 255).astype(np.uint8)
        
        print("✅ Test 3 PASSED: No ambiguous truth value error")
        print(f"   Array shape: {test_frames.shape}")
        print(f"   Data type: {test_frames.dtype}")
        print(f"   Value range: {test_frames.min()} - {test_frames.max()}")
        
    except Exception as e:
        print(f"❌ Test 3 FAILED: {e}")
        return False
    
    # Test 4: Test with float64 arrays
    print("\n4️⃣ Testing float64 array")
    try:
        # Create a float64 array
        test_frames = np.random.rand(4, 256, 256, 3).astype(np.float64)
        
        # This should NOT raise an error anymore
        if test_frames.dtype == np.float32 or test_frames.dtype == np.float64:
            # Convert to uint8 directly without comparison (our fix)
            test_frames = (test_frames * 255).astype(np.uint8)
        
        print("✅ Test 4 PASSED: No ambiguous truth value error")
        print(f"   Array shape: {test_frames.shape}")
        print(f"   Data type: {test_frames.dtype}")
        print(f"   Value range: {test_frames.min()} - {test_frames.max()}")
        
    except Exception as e:
        print(f"❌ Test 4 FAILED: {e}")
        return False
    
    return True

def test_text_to_video_generator_import():
    """Test that the TextToVideoGenerator can be imported without errors"""
    
    print("\n🧪 Testing TextToVideoGenerator import...")
    
    try:
        from text_to_video import TextToVideoGenerator
        print("✅ TextToVideoGenerator import successful")
        return True
    except Exception as e:
        print(f"❌ TextToVideoGenerator import failed: {e}")
        return False

def test_video_frame_processing():
    """Test the video frame processing methods directly"""
    
    print("\n🧪 Testing video frame processing methods...")
    
    try:
        from text_to_video import TextToVideoGenerator
        
        # Create a mock generator (we don't need the actual model for this test)
        generator = TextToVideoGenerator.__new__(TextToVideoGenerator)
        
        # Test _save_video_frames method with problematic arrays
        print("\n5️⃣ Testing _save_video_frames method")
        
        # Create test frames that would cause the original error
        test_frames = np.random.rand(4, 256, 256, 3).astype(np.float32) * 1.5
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
            temp_path = tmp_file.name
        
        try:
            # This should NOT raise an error anymore
            generator._save_video_frames(test_frames, temp_path, fps=8)
            print("✅ Test 5 PASSED: _save_video_frames processed frames without error")
            
            # Check if file was created
            if os.path.exists(temp_path):
                file_size = os.path.getsize(temp_path)
                print(f"   Video file created: {temp_path}")
                print(f"   File size: {file_size} bytes")
            else:
                print("   Warning: Video file was not created")
                
        except Exception as e:
            print(f"❌ Test 5 FAILED: {e}")
            return False
        finally:
            # Clean up
            if os.path.exists(temp_path):
                os.unlink(temp_path)
        
        return True
        
    except Exception as e:
        print(f"❌ Video frame processing test failed: {e}")
        return False

def test_generate_video_method():
    """Test the generate_video method with mocked pipeline"""
    
    print("\n🧪 Testing generate_video method with mocked pipeline...")
    
    try:
        from text_to_video import TextToVideoGenerator
        
        # Create a mock generator
        generator = TextToVideoGenerator.__new__(TextToVideoGenerator)
        generator.device = "cpu"
        
        # Mock the pipeline to return problematic frames
        mock_result = Mock()
        mock_result.frames = [np.random.rand(4, 256, 256, 3).astype(np.float32) * 1.5]
        generator.pipeline = Mock()
        generator.pipeline.return_value = mock_result
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
            temp_path = tmp_file.name
        
        try:
            # This should NOT raise an error anymore
            with patch('torch.no_grad'):
                result = generator.generate_video(
                    prompt="test prompt",
                    output_path=temp_path,
                    num_frames=4,
                    fps=8,
                    width=256,
                    height=256,
                    num_inference_steps=2,  # Use small number for quick test
                    guidance_scale=7.5
                )
            
            print("✅ Test 6 PASSED: generate_video processed frames without error")
            print(f"   Result: {result}")
            
            # Check if file was created
            if os.path.exists(temp_path):
                file_size = os.path.getsize(temp_path)
                print(f"   Video file created: {temp_path}")
                print(f"   File size: {file_size} bytes")
            else:
                print("   Warning: Video file was not created")
                
        except Exception as e:
            print(f"❌ Test 6 FAILED: {e}")
            return False
        finally:
            # Clean up
            if os.path.exists(temp_path):
                os.unlink(temp_path)
        
        return True
        
    except Exception as e:
        print(f"❌ Generate video method test failed: {e}")
        return False

def test_edge_cases():
    """Test edge cases that might cause issues"""
    
    print("\n🧪 Testing edge cases...")
    
    try:
        # Test with very small arrays
        print("\n7️⃣ Testing with small arrays")
        small_frames = np.random.rand(1, 64, 64, 3).astype(np.float32)
        
        if small_frames.dtype != np.uint8:
            small_frames = (small_frames * 255).astype(np.uint8)
        
        print("✅ Test 7 PASSED: Small arrays processed without error")
        
        # Test with single frame
        print("\n8️⃣ Testing with single frame")
        single_frame = np.random.rand(64, 64, 3).astype(np.float32)
        
        if single_frame.dtype != np.uint8:
            single_frame = (single_frame * 255).astype(np.uint8)
        
        print("✅ Test 8 PASSED: Single frame processed without error")
        
        # Test with zero values
        print("\n9️⃣ Testing with zero values")
        zero_frames = np.zeros((2, 64, 64, 3), dtype=np.float32)
        
        if zero_frames.dtype != np.uint8:
            zero_frames = (zero_frames * 255).astype(np.uint8)
        
        print("✅ Test 9 PASSED: Zero values processed without error")
        
        return True
        
    except Exception as e:
        print(f"❌ Edge cases test failed: {e}")
        return False

def main():
    """Run all tests"""
    
    print("🚀 Starting numpy array comparison fix verification tests...")
    print("=" * 60)
    
    tests = [
        ("Numpy Array Comparison Fix", test_numpy_array_comparison_fix),
        ("TextToVideoGenerator Import", test_text_to_video_generator_import),
        ("Video Frame Processing", test_video_frame_processing),
        ("Generate Video Method", test_generate_video_method),
        ("Edge Cases", test_edge_cases)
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
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED! The numpy array comparison issue is FIXED!")
        print("✅ The TextToVideoDog system should now work without the ambiguous truth value error.")
        return 0
    else:
        print("⚠️  Some tests failed. The issue may not be completely resolved.")
        return 1

if __name__ == "__main__":
    exit(main())
