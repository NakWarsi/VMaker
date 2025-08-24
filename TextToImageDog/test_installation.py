#!/usr/bin/env python3
"""
Test Installation Script for TextToImageDog
Verifies that all required dependencies are installed and working
"""

import sys
import importlib
import subprocess
from pathlib import Path

def test_import(module_name, package_name=None):
    """Test if a module can be imported"""
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name or module_name}")
        return True
    except ImportError as e:
        print(f"❌ {package_name or module_name}: {e}")
        return False

def test_torch_cuda():
    """Test if PyTorch CUDA is available"""
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✅ PyTorch CUDA: {torch.cuda.get_device_name(0)}")
            return True
        else:
            print("⚠️  PyTorch CUDA: Not available (CPU only)")
            return False
    except Exception as e:
        print(f"❌ PyTorch CUDA: {e}")
        return False

def test_huggingface_models():
    """Test if Hugging Face models can be accessed"""
    try:
        from huggingface_hub import HfApi
        api = HfApi()
        # Try to access a simple model info
        model_info = api.model_info("runwayml/stable-diffusion-v1-5")
        print(f"✅ Hugging Face Hub: Model access working")
        return True
    except Exception as e:
        print(f"❌ Hugging Face Hub: {e}")
        return False

def test_gradio():
    """Test if Gradio can be imported and basic functionality works"""
    try:
        import gradio as gr
        print(f"✅ Gradio: {gr.__version__}")
        return True
    except Exception as e:
        print(f"❌ Gradio: {e}")
        return False

def test_pillow():
    """Test if Pillow (PIL) is working"""
    try:
        from PIL import Image
        # Create a simple test image
        test_img = Image.new('RGB', (100, 100), color='red')
        test_img.save('test_image.png')
        Path('test_image.png').unlink()  # Clean up
        print(f"✅ Pillow: Image creation and saving working")
        return True
    except Exception as e:
        print(f"❌ Pillow: {e}")
        return False

def test_numpy():
    """Test if NumPy is working"""
    try:
        import numpy as np
        # Test basic operations
        arr = np.array([1, 2, 3, 4, 5])
        result = np.mean(arr)
        print(f"✅ NumPy: Basic operations working")
        return True
    except Exception as e:
        print(f"❌ NumPy: {e}")
        return False

def test_opencv():
    """Test if OpenCV is working"""
    try:
        import cv2
        print(f"✅ OpenCV: {cv2.__version__}")
        return True
    except Exception as e:
        print(f"❌ OpenCV: {e}")
        return False

def test_scikit_image():
    """Test if scikit-image is working"""
    try:
        import skimage
        print(f"✅ scikit-image: {skimage.__version__}")
        return True
    except Exception as e:
        print(f"❌ scikit-image: {e}")
        return False

def test_diffusers():
    """Test if diffusers library is working"""
    try:
        import diffusers
        print(f"✅ diffusers: {diffusers.__version__}")
        return True
    except Exception as e:
        print(f"❌ diffusers: {e}")
        return False

def test_transformers():
    """Test if transformers library is working"""
    try:
        import transformers
        print(f"✅ transformers: {transformers.__version__}")
        return True
    except Exception as e:
        print(f"❌ transformers: {e}")
        return False

def test_accelerate():
    """Test if accelerate library is working"""
    try:
        import accelerate
        print(f"✅ accelerate: {accelerate.__version__}")
        return True
    except Exception as e:
        print(f"❌ accelerate: {e}")
        return False

def test_local_modules():
    """Test if local modules can be imported"""
    try:
        from text_to_image import TextToImageGenerator
        print("✅ Local modules: text_to_image imported successfully")
        return True
    except Exception as e:
        print(f"❌ Local modules: {e}")
        return False

def main():
    """Main test function"""
    print("🎨 TextToImageDog Installation Test")
    print("=" * 50)
    
    # Test core dependencies
    print("\n📦 Core Dependencies:")
    core_tests = [
        ("torch", "PyTorch"),
        ("torchvision", "TorchVision"),
        ("numpy", "NumPy"),
        ("PIL", "Pillow"),
        ("matplotlib", "Matplotlib"),
        ("tqdm", "tqdm"),
    ]
    
    core_results = []
    for module, name in core_tests:
        core_results.append(test_import(module, name))
    
    # Test AI/ML libraries
    print("\n🤖 AI/ML Libraries:")
    ai_tests = [
        ("transformers", "Transformers"),
        ("diffusers", "Diffusers"),
        ("accelerate", "Accelerate"),
        ("datasets", "Datasets"),
        ("huggingface_hub", "Hugging Face Hub"),
    ]
    
    ai_results = []
    for module, name in ai_tests:
        ai_results.append(test_import(module, name))
    
    # Test image processing
    print("\n🖼️  Image Processing:")
    image_results = []
    image_results.append(test_pillow())
    image_results.append(test_opencv())
    image_results.append(test_scikit_image())
    
    # Test web interface
    print("\n🌐 Web Interface:")
    web_results = []
    web_results.append(test_gradio())
    
    # Test system capabilities
    print("\n⚙️  System Capabilities:")
    system_results = []
    system_results.append(test_torch_cuda())
    system_results.append(test_huggingface_models())
    
    # Test local modules
    print("\n📁 Local Modules:")
    local_results = []
    local_results.append(test_local_modules())
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Summary:")
    
    all_results = core_results + ai_results + image_results + web_results + system_results + local_results
    passed = sum(all_results)
    total = len(all_results)
    
    print(f"Total tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    print(f"Success rate: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("\n🎉 All tests passed! Installation is complete and ready to use.")
        print("\n🚀 You can now:")
        print("  • Run: python text_to_image.py --prompt 'your prompt'")
        print("  • Launch web interface: python gradio_interface.py")
        print("  • Run demo: python run_demo.py")
        return True
    else:
        print("\n❌ Some tests failed. Please check the errors above and reinstall missing dependencies.")
        print("\n💡 Try running: pip install -r requirements.txt")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
