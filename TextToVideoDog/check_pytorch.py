#!/usr/bin/env python3
"""
Check PyTorch installation and CUDA support
"""

import torch

def check_pytorch():
    """Check PyTorch installation and CUDA support"""
    
    print("🔍 Checking PyTorch installation...")
    print(f"PyTorch version: {torch.__version__}")
    print(f"CUDA available: {torch.cuda.is_available()}")
    
    if torch.version.cuda:
        print(f"CUDA version: {torch.version.cuda}")
    else:
        print("CUDA version: Not available")
    
    if torch.cuda.is_available():
        print(f"GPU device: {torch.cuda.get_device_name()}")
        print(f"GPU memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
    else:
        print("❌ CUDA is not available - PyTorch was not compiled with CUDA support")
        print("💡 To enable GPU support, you need to install PyTorch with CUDA support")
        print("   Visit: https://pytorch.org/get-started/locally/")
        print("   Or run: pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118")

if __name__ == "__main__":
    check_pytorch()
