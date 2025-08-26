#!/usr/bin/env python3
"""
Setup script for TextToVideoDog package
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return "Text-to-Video Generation using AI models"

# Read requirements
def read_requirements():
    requirements_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    if os.path.exists(requirements_path):
        with open(requirements_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return []

setup(
    name="texttovideodog",
    version="1.0.0",
    author="VMaker Team",
    author_email="contact@vmaker.com",
    description="AI-powered text-to-video generation system",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/vmaker/texttovideodog",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Multimedia :: Video",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=1.0.0",
        ],
        "gpu": [
            "torch>=2.0.0+cu118",
            "torchvision>=0.15.0+cu118",
        ],
    },
    entry_points={
        "console_scripts": [
            "texttovideodog=text_to_video:main",
            "ttvd-demo=run_demo:main",
            "ttvd-batch=batch_processor:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.txt", "*.md", "*.py"],
    },
    keywords=[
        "ai", "artificial-intelligence", "video-generation", "text-to-video",
        "diffusion", "machine-learning", "deep-learning", "pytorch",
        "huggingface", "gradio", "multimedia"
    ],
    project_urls={
        "Bug Reports": "https://github.com/vmaker/texttovideodog/issues",
        "Source": "https://github.com/vmaker/texttovideodog",
        "Documentation": "https://github.com/vmaker/texttovideodog#readme",
    },
)
