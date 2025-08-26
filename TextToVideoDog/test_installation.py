#!/usr/bin/env python3
"""
Test script to verify TextToVideoDog installation
"""

import sys
import importlib
import subprocess

def test_import(module_name, package_name=None):
    """Test if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name or module_name}")
        return True
    except ImportError as e:
        print(f"❌ {package_name or module_name}: {e}")
        return False

def test_pytorch_cuda():
    """Test PyTorch CUDA availability"""
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✅ PyTorch CUDA: {torch.cuda.get_device_name(0)}")
            return True
        else:
            print("⚠️  PyTorch CUDA: Not available (will use CPU)")
            return False
    except Exception as e:
        print(f"❌ PyTorch CUDA: {e}")
        return False

def test_huggingface_access():
    """Test Hugging Face model access"""
    try:
        from huggingface_hub import HfApi
        api = HfApi()
        # Try to access a simple model
        api.model_info("damo-vilab/text-to-video-ms-1.7b")
        print("✅ Hugging Face access")
        return True
    except Exception as e:
        print(f"⚠️  Hugging Face access: {e}")
        return False

def main():
    """Run installation tests"""
    print("🧪 Testing TextToVideoDog Installation")
    print("=" * 50)
    
    # Core dependencies
    print("\n📦 Core Dependencies:")
    core_modules = [
        ("torch", "PyTorch"),
        ("torchvision", "TorchVision"),
        ("transformers", "Transformers"),
        ("diffusers", "Diffusers"),
        ("accelerate", "Accelerate"),
        ("gradio", "Gradio"),
    ]
    
    core_success = all(test_import(module, name) for module, name in core_modules)
    
    # Image/Video processing
    print("\n🎬 Video Processing:")
    video_modules = [
        ("PIL", "Pillow"),
        ("cv2", "OpenCV"),
        ("skimage", "Scikit-image"),
        ("imageio", "ImageIO"),
        ("moviepy", "MoviePy"),
        ("av", "PyAV"),
    ]
    
    video_success = all(test_import(module, name) for module, name in video_modules)
    
    # Utilities
    print("\n🔧 Utilities:")
    util_modules = [
        ("numpy", "NumPy"),
        ("matplotlib", "Matplotlib"),
        ("tqdm", "TQDM"),
        ("datasets", "Datasets"),
        ("safetensors", "Safetensors"),
    ]
    
    util_success = all(test_import(module, name) for module, name in util_modules)
    
    # System tests
    print("\n🖥️  System Tests:")
    pytorch_cuda = test_pytorch_cuda()
    hf_access = test_huggingface_access()
    
    # Test local modules
    print("\n🏠 Local Modules:")
    local_modules = [
        ("text_to_video", "TextToVideoGenerator"),
    ]
    
    local_success = all(test_import(module, name) for module, name in local_modules)
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Installation Summary:")
    
    total_tests = len(core_modules) + len(video_modules) + len(util_modules) + 4  # +4 for system and local tests
    passed_tests = sum([
        core_success * len(core_modules),
        video_success * len(video_modules),
        util_success * len(util_modules),
        pytorch_cuda or True,  # CUDA not required
        hf_access or True,     # HF access not required
        local_success * len(local_modules)
    ])
    
    print(f"Tests passed: {passed_tests}/{total_tests}")
    
    if passed_tests >= total_tests - 2:  # Allow 2 failures (CUDA/HF)
        print("✅ Installation successful!")
        print("\n🚀 You can now run:")
        print("   python gradio_interface.py    # Web interface")
        print("   python run_demo.py           # Demo script")
        print("   python text_to_video.py --help  # Command line")
        return 0
    else:
        print("❌ Installation incomplete. Please check the errors above.")
        return 1

if __name__ == "__main__":
    exit(main())
