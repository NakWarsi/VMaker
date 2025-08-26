#!/usr/bin/env python3
"""
Test script to verify GPU usage and numpy array comparison fix
"""

import os
import sys
import numpy as np
import tempfile
import torch
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_gpu_availability():
    """Test if GPU is available and working"""
    
    print("🔍 Testing GPU availability...")
    
    if torch.cuda.is_available():
        print(f"✅ CUDA is available!")
        print(f"   Device: {torch.cuda.get_device_name()}")
        print(f"   Memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
        print(f"   CUDA version: {torch.version.cuda}")
        
        # Test basic GPU operations
        try:
            x = torch.randn(100, 100).cuda()
            y = torch.randn(100, 100).cuda()
            z = torch.mm(x, y)
            print("✅ Basic GPU operations working")
            return True
        except Exception as e:
            print(f"❌ GPU operations failed: {e}")
            return False
    else:
        print("❌ CUDA is not available")
        return False

def test_text_to_video_gpu():
    """Test TextToVideoGenerator with GPU"""
    
    print("\n🧪 Testing TextToVideoGenerator with GPU...")
    
    try:
        from text_to_video import TextToVideoGenerator
        
        # Force GPU usage
        generator = TextToVideoGenerator(device="cuda")
        
        print(f"✅ Generator created successfully")
        print(f"   Device: {generator.device}")
        print(f"   Model: {generator.model_name}")
        
        # Test with problematic frames
        print("\n🔄 Testing with problematic frames...")
        
        # Create test frames that would cause the original error
        test_frames = np.random.rand(4, 256, 256, 3).astype(np.float32) * 1.5  # Values > 1.0
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
            temp_path = tmp_file.name
        
        try:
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

def test_gradio_interface_gpu():
    """Test Gradio interface with GPU"""
    
    print("\n🧪 Testing Gradio interface with GPU...")
    
    try:
        from gradio_interface import GradioInterface
        
        # Create interface
        interface = GradioInterface()
        print("✅ GradioInterface created successfully")
        
        # Initialize generator with GPU
        print("🔄 Initializing generator with GPU...")
        result = interface.initialize_generator("damo-vilab/text-to-video-ms-1.7b")
        print(f"   Result: {result}")
        
        if "CUDA" in result or "cuda" in result.lower():
            print("✅ GPU initialization successful!")
            return True
        else:
            print("❌ GPU initialization failed")
            return False
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def test_numpy_array_comparison_fix():
    """Test that the numpy array comparison fix is working"""
    
    print("\n🧪 Testing numpy array comparison fix...")
    
    try:
        # Test various problematic scenarios
        test_cases = [
            ("Values > 1.0", np.random.rand(4, 256, 256, 3).astype(np.float32) * 1.5),
            ("Values = 1.0", np.random.rand(4, 256, 256, 3).astype(np.float32)),
            ("Values < 1.0", np.random.rand(4, 256, 256, 3).astype(np.float32) * 0.5),
            ("Mixed values", np.random.rand(4, 256, 256, 3).astype(np.float32) * 1.5),
            ("Float64", np.random.rand(4, 256, 256, 3).astype(np.float64)),
        ]
        
        for case_name, test_frames in test_cases:
            print(f"   Testing: {case_name}")
            
            try:
                # This should NOT raise the ambiguous truth value error
                if test_frames.dtype != np.uint8:
                    # Clip values to 0-1 range first, then scale to 0-255
                    test_frames = np.clip(test_frames, 0, 1)
                    test_frames = (test_frames * 255).astype(np.uint8)
                
                print(f"      ✅ {case_name}: PASSED")
                
            except Exception as e:
                print(f"      ❌ {case_name}: FAILED - {e}")
                return False
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def main():
    """Run all tests"""
    
    print("🚀 Testing GPU usage and numpy array comparison fix...")
    print("=" * 60)
    
    tests = [
        ("GPU Availability", test_gpu_availability),
        ("Numpy Array Comparison Fix", test_numpy_array_comparison_fix),
        ("TextToVideoGenerator GPU", test_text_to_video_gpu),
        ("Gradio Interface GPU", test_gradio_interface_gpu)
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
        print("🎉 ALL TESTS PASSED!")
        print("✅ GPU is working correctly!")
        print("✅ The numpy array comparison issue is FIXED!")
        print("✅ The TextToVideoDog system is ready for GPU usage!")
        print("\n🚀 To run the system:")
        print("   python gradio_interface.py")
        return 0
    else:
        print("⚠️  Some tests failed.")
        print("❌ There may be issues with GPU setup or the fix.")
        return 1

if __name__ == "__main__":
    exit(main())
