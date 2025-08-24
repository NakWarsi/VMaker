#!/usr/bin/env python3
"""
Setup script for AI Text-to-Audio Generator
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    readme_path = os.path.join(os.path.dirname(__file__), 'README.md')
    if os.path.exists(readme_path):
        with open(readme_path, 'r', encoding='utf-8') as f:
            return f.read()
    return "AI Text-to-Audio Generator"

# Read requirements
def read_requirements():
    requirements_path = os.path.join(os.path.dirname(__file__), 'requirements.txt')
    if os.path.exists(requirements_path):
        with open(requirements_path, 'r', encoding='utf-8') as f:
            return [line.strip() for line in f if line.strip() and not line.startswith('#')]
    return []

setup(
    name="ai-text-to-audio",
    version="1.0.0",
    author="VMaker Team",
    author_email="contact@vmaker.com",
    description="AI-based text-to-audio generation system with speech and music capabilities",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/vmaker/VMaker",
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
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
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
        "music": [
            "audiocraft>=1.0.0",
        ],
        "full": [
            "audiocraft>=1.0.0",
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=1.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "text-to-audio=text_to_audio:main",
            "audio-batch=batch_processor:main",
            "audio-demo=run_demo:main",
            "audio-web=gradio_interface:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.md", "*.txt", "*.json"],
    },
    keywords=[
        "ai",
        "audio",
        "text-to-speech",
        "text-to-music",
        "machine-learning",
        "deep-learning",
        "nlp",
        "speech-synthesis",
        "music-generation",
    ],
    project_urls={
        "Bug Reports": "https://github.com/vmaker/VMaker/issues",
        "Source": "https://github.com/vmaker/VMaker",
        "Documentation": "https://github.com/vmaker/VMaker/blob/main/TextToAudioDog/README.md",
    },
)
