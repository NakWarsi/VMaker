#!/usr/bin/env python3
"""
Automated Installation Script for TextToImageDog
Handles dependency installation and setup
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python {version.major}.{version.minor} is not supported. Please use Python 3.8 or higher.")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def install_pip():
    """Ensure pip is available"""
    try:
        import pip
        print("✅ pip is available")
        return True
    except ImportError:
        print("❌ pip is not available. Please install pip first.")
        return False

def upgrade_pip():
    """Upgrade pip to latest version"""
    return run_command(
        f"{sys.executable} -m pip install --upgrade pip",
        "Upgrading pip"
    )

def install_requirements():
    """Install requirements from requirements.txt"""
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("❌ requirements.txt not found")
        return False
    
    return run_command(
        f"{sys.executable} -m pip install -r requirements.txt",
        "Installing dependencies"
    )

def install_torch_gpu():
    """Install PyTorch with GPU support if CUDA is available"""
    try:
        import torch
        if torch.cuda.is_available():
            print("✅ CUDA is available, PyTorch GPU support should be working")
            return True
        else:
            print("⚠️  CUDA not available, using CPU-only PyTorch")
            return True
    except ImportError:
        print("❌ PyTorch not installed")
        return False

def create_directories():
    """Create necessary directories"""
    directories = ["outputs", "models", "logs", "temp"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")

def test_installation():
    """Test the installation"""
    print("\n🧪 Testing installation...")
    return run_command(
        f"{sys.executable} test_installation.py",
        "Running installation tests"
    )

def main():
    """Main installation function"""
    print("🎨 TextToImageDog Installation")
    print("=" * 50)
    
    # Check system requirements
    print("\n📋 System Requirements Check:")
    if not check_python_version():
        return False
    
    if not install_pip():
        return False
    
    # Upgrade pip
    print("\n📦 Package Management:")
    upgrade_pip()
    
    # Install dependencies
    print("\n📦 Installing Dependencies:")
    if not install_requirements():
        print("❌ Failed to install dependencies")
        return False
    
    # Check PyTorch installation
    print("\n🤖 AI Framework Check:")
    install_torch_gpu()
    
    # Create directories
    print("\n📁 Creating Directories:")
    create_directories()
    
    # Test installation
    print("\n🧪 Installation Testing:")
    if not test_installation():
        print("❌ Installation test failed")
        return False
    
    print("\n" + "=" * 50)
    print("🎉 Installation completed successfully!")
    print("\n🚀 You can now:")
    print("  • Generate images: python text_to_image.py --prompt 'your prompt'")
    print("  • Launch web interface: python gradio_interface.py")
    print("  • Run demo: python run_demo.py")
    print("  • Test installation: python test_installation.py")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
