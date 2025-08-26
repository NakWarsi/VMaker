#!/usr/bin/env python3
"""
Automated installation script for TextToVideoDog
"""

import os
import sys
import subprocess
import platform

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python {version.major}.{version.minor} is not supported. Please use Python 3.8+")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def install_pip():
    """Install/upgrade pip"""
    return run_command(f"{sys.executable} -m pip install --upgrade pip", "Upgrading pip")

def install_requirements():
    """Install requirements"""
    return run_command(f"{sys.executable} -m pip install -r requirements.txt", "Installing requirements")

def check_pytorch_gpu():
    """Check PyTorch GPU support"""
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✅ PyTorch GPU support available: {torch.cuda.get_device_name(0)}")
            return True
        else:
            print("⚠️  PyTorch GPU support not available (will use CPU)")
            return False
    except ImportError:
        print("❌ PyTorch not installed")
        return False

def create_directories():
    """Create necessary directories"""
    directories = ["output", "batch_output", "variations", "demo_output"]
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    print("✅ Created necessary directories")

def run_installation_test():
    """Run installation test"""
    return run_command(f"{sys.executable} test_installation.py", "Running installation test")

def main():
    """Main installation function"""
    print("🚀 TextToVideoDog Installation")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        return 1
    
    # Install pip
    if not install_pip():
        return 1
    
    # Install requirements
    if not install_requirements():
        return 1
    
    # Check PyTorch GPU
    check_pytorch_gpu()
    
    # Create directories
    create_directories()
    
    # Run installation test
    if not run_installation_test():
        print("⚠️  Installation test failed, but installation may still work")
    
    print("\n🎉 Installation completed!")
    print("\n🚀 Next steps:")
    print("   1. Run: python gradio_interface.py")
    print("   2. Open browser to: http://localhost:7860")
    print("   3. Or run: python run_demo.py for a quick demo")
    
    return 0

if __name__ == "__main__":
    exit(main())
