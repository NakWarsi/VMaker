#!/usr/bin/env python3
"""
Installation script for TextToAudioDog
Automates the setup process for easy installation
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_banner():
    """Print installation banner"""
    print("🎵 TextToAudioDog Installation")
    print("=" * 50)
    print("AI-based Text-to-Audio Generation System")
    print("=" * 50)

def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python {version.major}.{version.minor} detected")
        print("   TextToAudioDog requires Python 3.8 or higher")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} detected")
    return True

def check_pip():
    """Check if pip is available"""
    print("🔍 Checking pip availability...")
    
    try:
        subprocess.run([sys.executable, "-m", "pip", "--version"], 
                      check=True, capture_output=True)
        print("✅ pip is available")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ pip not found")
        print("   Please install pip first")
        return False

def upgrade_pip():
    """Upgrade pip to latest version"""
    print("🔧 Upgrading pip...")
    
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "pip"], 
                      check=True)
        print("✅ pip upgraded successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Failed to upgrade pip: {e}")
        print("   Continuing with current version...")
        return False

def install_requirements():
    """Install required packages"""
    print("📦 Installing required packages...")
    
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("❌ requirements.txt not found")
        return False
    
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True)
        print("✅ Required packages installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def install_optional_packages():
    """Install optional packages"""
    print("📦 Installing optional packages...")
    
    optional_packages = [
        "audiocraft",  # For music generation
        "pytest",      # For testing
        "black",       # For code formatting
    ]
    
    for package in optional_packages:
        try:
            print(f"  Installing {package}...")
            subprocess.run([sys.executable, "-m", "pip", "install", package], 
                          check=True, capture_output=True)
            print(f"  ✅ {package} installed")
        except subprocess.CalledProcessError:
            print(f"  ⚠️  Failed to install {package} (optional)")

def create_directories():
    """Create necessary directories"""
    print("📁 Creating directories...")
    
    directories = [
        "demo_output",
        "interactive_output", 
        "batch_output",
        "batch_output/speech",
        "batch_output/music",
        "batch_output/logs"
    ]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"  ✅ Created {directory}/")

def run_tests():
    """Run installation tests"""
    print("🧪 Running installation tests...")
    
    try:
        result = subprocess.run([sys.executable, "test_installation.py"], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Installation tests passed")
            return True
        else:
            print("⚠️  Some tests failed, but installation may still work")
            print("   Check the output above for details")
            return False
            
    except FileNotFoundError:
        print("⚠️  test_installation.py not found, skipping tests")
        return True

def show_next_steps():
    """Show next steps for the user"""
    print("\n" + "=" * 50)
    print("🎉 Installation Complete!")
    print("=" * 50)
    
    print("\n📋 Next Steps:")
    print("1. Test the installation:")
    print("   python test_installation.py")
    
    print("\n2. Run a quick demo:")
    print("   python run_demo.py")
    
    print("\n3. Start the web interface:")
    print("   python gradio_interface.py")
    print("   Then open http://localhost:7860 in your browser")
    
    print("\n4. Process batch files:")
    print("   python batch_processor.py --create-samples")
    print("   python batch_processor.py --input sample_texts.txt")
    
    print("\n5. Generate audio from command line:")
    print("   python text_to_audio.py --text 'Hello world!' --output test.wav")
    
    print("\n📚 Documentation:")
    print("   Read README.md for detailed usage instructions")
    
    print("\n🆘 Need help?")
    print("   - Check the troubleshooting section in README.md")
    print("   - Run python test_installation.py for diagnostics")

def main():
    """Main installation function"""
    print_banner()
    
    # Check prerequisites
    if not check_python_version():
        return False
    
    if not check_pip():
        return False
    
    # Upgrade pip
    upgrade_pip()
    
    # Install requirements
    if not install_requirements():
        print("❌ Installation failed at requirements step")
        return False
    
    # Install optional packages
    install_optional_packages()
    
    # Create directories
    create_directories()
    
    # Run tests
    run_tests()
    
    # Show next steps
    show_next_steps()
    
    return True

if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n⏹️  Installation interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Installation failed with error: {e}")
        sys.exit(1)
