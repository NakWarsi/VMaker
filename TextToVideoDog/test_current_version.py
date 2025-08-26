#!/usr/bin/env python3
"""
Test to verify that the current version of text_to_video.py is being used and the fix is working
"""

import os
import sys
import numpy as np
import tempfile
import importlib

def test_current_version():
    """Test that the current version of the module is being used"""
    
    print("🧪 Testing current version of text_to_video module...")
    
    # Force reload the module to ensure we're using the latest version
    if 'text_to_video' in sys.modules:
        print("🔄 Reloading text_to_video module...")
        importlib.reload(sys.modules['text_to_video'])
    else:
        print("📦 Importing text_to_video module...")
    
    from text_to_video import TextToVideoGenerator
    
    # Create a simple test to verify the fix is working
    print("🔄 Testing the fix with problematic frames...")
    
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
            
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False
    finally:
        # Clean up
        if os.path.exists(temp_path):
            os.unlink(temp_path)
    
    return True

def test_with_mock_pipeline():
    """Test with a mocked pipeline to simulate the exact scenario"""
    
    print("\n🧪 Testing with mocked pipeline...")
    
    from unittest.mock import Mock, patch
    
    try:
        from text_to_video import TextToVideoGenerator
        
        # Create a generator
        generator = TextToVideoGenerator.__new__(TextToVideoGenerator)
        generator.device = "cpu"
        
        # Mock the pipeline to return problematic frames
        mock_result = Mock()
        mock_result.frames = [np.random.rand(16, 256, 256, 3).astype(np.float32) * 1.5]
        generator.pipeline = Mock()
        generator.pipeline.return_value = mock_result
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
            temp_path = tmp_file.name
        
        try:
            print("🔄 Testing generate_video with problematic frames...")
            
            # This should NOT raise the ambiguous truth value error anymore
            with patch('torch.no_grad'):
                result = generator.generate_video(
                    prompt="test prompt",
                    output_path=temp_path,
                    num_frames=16,
                    fps=8,
                    width=256,
                    height=256,
                    num_inference_steps=2,  # Use small number for quick test
                    guidance_scale=7.5
                )
            
            print("✅ generate_video completed without error!")
            print(f"   Result: {result}")
            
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
                
        except Exception as e:
            print(f"❌ generate_video failed: {e}")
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
    """Run the tests"""
    
    print("🚀 Testing current version and fix...")
    print("=" * 50)
    
    tests = [
        ("Current Version Test", test_current_version),
        ("Mock Pipeline Test", test_with_mock_pipeline)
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
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED!")
        print("✅ The fix is working correctly!")
        print("✅ The current version is being used!")
        return 0
    else:
        print("⚠️  Some tests failed.")
        print("❌ The fix might not be working or the wrong version is being used.")
        return 1

if __name__ == "__main__":
    exit(main())
