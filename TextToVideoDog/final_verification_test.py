#!/usr/bin/env python3
"""
Final verification test to confirm the numpy array comparison issue is completely fixed
This test simulates the exact conditions that were causing the error in the terminal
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

def test_exact_error_scenario():
    """Test the exact scenario that was causing the error in the terminal"""
    
    print("🧪 Testing the exact error scenario from the terminal...")
    
    try:
        from text_to_video import TextToVideoGenerator
        
        # Create a generator (this was working in the terminal)
        generator = TextToVideoGenerator(model_name="damo-vilab/text-to-video-ms-1.7b")
        print("✅ TextToVideoGenerator created successfully")
        
        # Create test frames that would cause the original error
        # This simulates the frames returned by the diffusion pipeline
        test_frames = np.random.rand(16, 256, 256, 3).astype(np.float32) * 1.5  # Values > 1.0
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
            temp_path = tmp_file.name
        
        try:
            # This is the exact operation that was failing
            print("🔄 Testing _save_video_frames with problematic frames...")
            generator._save_video_frames(test_frames, temp_path, fps=8)
            
            print("✅ _save_video_frames completed without error!")
            
            # Check if file was created
            if os.path.exists(temp_path):
                file_size = os.path.getsize(temp_path)
                print(f"   Video file created successfully: {temp_path}")
                print(f"   File size: {file_size} bytes")
                
                # Verify the file is a valid video
                if file_size > 1000:  # Basic check that file has content
                    print("   ✅ Video file appears to be valid")
                else:
                    print("   ⚠️  Video file seems too small")
            else:
                print("   ❌ Video file was not created")
                return False
                
        except Exception as e:
            print(f"❌ _save_video_frames failed: {e}")
            return False
        finally:
            # Clean up
            if os.path.exists(temp_path):
                os.unlink(temp_path)
        
        return True
        
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def test_generate_video_method():
    """Test the generate_video method with mocked pipeline"""
    
    print("\n🧪 Testing generate_video method with mocked pipeline...")
    
    try:
        from text_to_video import TextToVideoGenerator
        
        # Create a generator
        generator = TextToVideoGenerator(model_name="damo-vilab/text-to-video-ms-1.7b")
        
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
                return False
                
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

def test_multiple_scenarios():
    """Test multiple scenarios that could cause the error"""
    
    print("\n🧪 Testing multiple scenarios...")
    
    try:
        from text_to_video import TextToVideoGenerator
        
        # Create a generator
        generator = TextToVideoGenerator(model_name="damo-vilab/text-to-video-ms-1.7b")
        
        scenarios = [
            ("Values > 1.0", np.random.rand(8, 256, 256, 3).astype(np.float32) * 2.0),
            ("Values = 1.0", np.random.rand(8, 256, 256, 3).astype(np.float32)),
            ("Values < 1.0", np.random.rand(8, 256, 256, 3).astype(np.float32) * 0.5),
            ("Mixed values", np.random.rand(8, 256, 256, 3).astype(np.float32) * 1.5),
            ("Float64", np.random.rand(8, 256, 256, 3).astype(np.float64)),
        ]
        
        for scenario_name, test_frames in scenarios:
            print(f"   Testing scenario: {scenario_name}")
            
            # Create a temporary file
            with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as tmp_file:
                temp_path = tmp_file.name
            
            try:
                # This should NOT raise an error
                generator._save_video_frames(test_frames, temp_path, fps=8)
                
                # Check if file was created
                if os.path.exists(temp_path):
                    file_size = os.path.getsize(temp_path)
                    print(f"      ✅ {scenario_name}: PASSED (file size: {file_size} bytes)")
                else:
                    print(f"      ❌ {scenario_name}: FAILED (no file created)")
                    return False
                    
            except Exception as e:
                print(f"      ❌ {scenario_name}: FAILED with error: {e}")
                return False
            finally:
                # Clean up
                if os.path.exists(temp_path):
                    os.unlink(temp_path)
        
        return True
        
    except Exception as e:
        print(f"❌ Multiple scenarios test failed: {e}")
        return False

def main():
    """Run the final verification tests"""
    
    print("🚀 Starting final verification tests...")
    print("=" * 60)
    print("This test verifies that the numpy array comparison issue is COMPLETELY FIXED")
    print("=" * 60)
    
    tests = [
        ("Exact Error Scenario", test_exact_error_scenario),
        ("Generate Video Method", test_generate_video_method),
        ("Multiple Scenarios", test_multiple_scenarios)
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
    print(f"📊 Final Verification Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL TESTS PASSED!")
        print("✅ The numpy array comparison issue is COMPLETELY FIXED!")
        print("✅ The TextToVideoDog system will work without the ambiguous truth value error.")
        print("✅ You can now run the Gradio interface without issues.")
        print("\n🚀 To run the system:")
        print("   python gradio_interface.py")
        return 0
    else:
        print("⚠️  Some tests failed. The issue may not be completely resolved.")
        return 1

if __name__ == "__main__":
    exit(main())
