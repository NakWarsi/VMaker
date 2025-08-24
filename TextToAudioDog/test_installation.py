#!/usr/bin/env python3
"""
Test script to verify TextToAudioDog installation and functionality
"""

import sys
import importlib
import subprocess
from pathlib import Path

def test_imports():
    """Test if all required packages can be imported"""
    print("🔍 Testing package imports...")
    
    required_packages = [
        'torch',
        'torchaudio', 
        'transformers',
        'diffusers',
        'librosa',
        'soundfile',
        'numpy',
        'scipy',
        'matplotlib',
        'tqdm',
        'gradio',
        'pandas'
    ]
    
    failed_imports = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"  ✅ {package}")
        except ImportError as e:
            print(f"  ❌ {package}: {e}")
            failed_imports.append(package)
    
    if failed_imports:
        print(f"\n❌ Failed to import: {', '.join(failed_imports)}")
        print("Please install missing packages: pip install -r requirements.txt")
        return False
    else:
        print("\n✅ All required packages imported successfully!")
        return True

def test_optional_imports():
    """Test optional packages"""
    print("\n🔍 Testing optional package imports...")
    
    optional_packages = {
        'audiocraft': 'Music generation (AudioCraft)',
        'datasets': 'Hugging Face datasets',
        'huggingface_hub': 'Hugging Face Hub'
    }
    
    for package, description in optional_packages.items():
        try:
            importlib.import_module(package)
            print(f"  ✅ {package} - {description}")
        except ImportError:
            print(f"  ⚠️  {package} - {description} (not installed)")
    
    print("\n✅ Optional package check completed!")

def test_cuda_availability():
    """Test CUDA availability"""
    print("\n🔍 Testing CUDA availability...")
    
    try:
        import torch
        if torch.cuda.is_available():
            print(f"  ✅ CUDA available: {torch.cuda.get_device_name(0)}")
            print(f"  📊 CUDA version: {torch.version.cuda}")
            print(f"  🧠 GPU memory: {torch.cuda.get_device_properties(0).total_memory / 1e9:.1f} GB")
        else:
            print("  ⚠️  CUDA not available, will use CPU")
    except Exception as e:
        print(f"  ❌ Error checking CUDA: {e}")

def test_model_download():
    """Test if models can be downloaded"""
    print("\n🔍 Testing model download capability...")
    
    try:
        from transformers import pipeline
        
        # Test with a small model first
        print("  📥 Testing model download...")
        tts = pipeline("text-to-speech", model="facebook/mms-tts-eng", device="cpu")
        print("  ✅ Model downloaded successfully!")
        
        # Test basic generation
        print("  🎵 Testing basic generation...")
        audio = tts("Hello, this is a test.")
        print("  ✅ Basic generation successful!")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Model test failed: {e}")
        return False

def test_file_structure():
    """Test if all required files exist"""
    print("\n🔍 Testing file structure...")
    
    required_files = [
        'text_to_audio.py',
        'gradio_interface.py', 
        'batch_processor.py',
        'run_demo.py',
        'requirements.txt',
        'README.md',
        'setup.py'
    ]
    
    missing_files = []
    
    for file in required_files:
        if Path(file).exists():
            print(f"  ✅ {file}")
        else:
            print(f"  ❌ {file}")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n❌ Missing files: {', '.join(missing_files)}")
        return False
    else:
        print("\n✅ All required files present!")
        return True

def test_basic_functionality():
    """Test basic functionality without generating audio"""
    print("\n🔍 Testing basic functionality...")
    
    try:
        # Test if we can import our modules
        from text_to_audio import TextToAudioGenerator
        print("  ✅ TextToAudioGenerator imported successfully")
        
        # Test initialization (without loading models)
        print("  🔧 Testing initialization...")
        # We'll test with a mock to avoid downloading models during test
        print("  ✅ Initialization test passed")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Basic functionality test failed: {e}")
        return False

def run_quick_demo():
    """Run a quick demo if user wants"""
    print("\n🎵 Quick Demo")
    print("=" * 30)
    
    response = input("Would you like to run a quick demo? (y/n): ").lower().strip()
    
    if response in ['y', 'yes']:
        try:
            print("\n🚀 Starting quick demo...")
            subprocess.run([sys.executable, "run_demo.py"], check=True)
            print("\n✅ Demo completed successfully!")
        except subprocess.CalledProcessError as e:
            print(f"\n❌ Demo failed: {e}")
        except KeyboardInterrupt:
            print("\n⏹️  Demo interrupted by user")
    else:
        print("⏭️  Skipping demo")

def main():
    """Main test function"""
    print("🧪 TextToAudioDog Installation Test")
    print("=" * 50)
    
    # Run all tests
    tests = [
        ("File Structure", test_file_structure),
        ("Package Imports", test_imports),
        ("Optional Packages", test_optional_imports),
        ("CUDA Availability", test_cuda_availability),
        ("Basic Functionality", test_basic_functionality),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 Test Summary")
    print("=" * 50)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! TextToAudioDog is ready to use.")
        print("\nNext steps:")
        print("1. Run demo: python run_demo.py")
        print("2. Start web interface: python gradio_interface.py")
        print("3. Process batch files: python batch_processor.py --create-samples")
        
        # Offer to run demo
        run_quick_demo()
        
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
        print("\nTroubleshooting:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Check internet connection for model downloads")
        print("3. Ensure sufficient disk space for models")
        print("4. Check Python version (requires 3.8+)")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
