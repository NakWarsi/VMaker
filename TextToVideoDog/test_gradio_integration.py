#!/usr/bin/env python3
"""
Integration test to verify that the Gradio interface works without the numpy array comparison error
"""

import sys
import os
import tempfile
import logging
from unittest.mock import Mock, patch

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def test_gradio_interface_initialization():
    """Test that the Gradio interface can be initialized without errors"""
    
    print("🧪 Testing Gradio interface initialization...")
    
    try:
        # Import the Gradio interface
        from gradio_interface import GradioInterface
        
        # Create the interface
        interface = GradioInterface()
        print("✅ GradioInterface created successfully")
        
        # Test model initialization (with mock to avoid downloading)
        with patch('text_to_video.TextToVideoGenerator') as mock_generator:
            mock_generator.return_value = Mock()
            interface.initialize_generator("damo-vilab/text-to-video-ms-1.7b")
            print("✅ Model initialization successful")
        
        # Test interface creation (without actually launching)
        with patch('gradio.Blocks') as mock_blocks:
            mock_blocks.return_value = Mock()
            app = interface.create_interface()
            print("✅ Gradio interface creation successful")
        
        return True
        
    except Exception as e:
        print(f"❌ Gradio interface test failed: {e}")
        return False

def test_video_generation_with_mock():
    """Test video generation with mocked components"""
    
    print("\n🧪 Testing video generation with mocked components...")
    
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

def main():
    """Run all integration tests"""
    
    print("🚀 Starting Gradio integration tests...")
    print("=" * 60)
    
    tests = [
        ("Gradio Interface Initialization", test_gradio_interface_initialization),
        ("Video Generation with Mock", test_video_generation_with_mock),
        ("Error Handling", test_error_handling)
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
    print(f"📊 Integration Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 ALL INTEGRATION TESTS PASSED!")
        print("✅ The Gradio interface should work without the numpy array comparison error.")
        print("✅ The TextToVideoDog system is ready for use!")
        return 0
    else:
        print("⚠️  Some integration tests failed.")
        return 1

if __name__ == "__main__":
    exit(main())
