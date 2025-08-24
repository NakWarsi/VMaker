#!/usr/bin/env python3
"""
Setup script for TextToImageDog
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="texttoimagedog",
    version="1.0.0",
    author="VMaker Team",
    author_email="contact@vmaker.com",
    description="AI-powered text-to-image generation using open-source models",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/vmaker/texttoimagedog",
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
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Multimedia :: Graphics",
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
            "texttoimagedog=text_to_image:main",
            "ttid-demo=run_demo:main",
            "ttid-batch=batch_processor:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.txt", "*.md", "*.py"],
    },
    keywords="ai, machine-learning, text-to-image, stable-diffusion, image-generation",
    project_urls={
        "Bug Reports": "https://github.com/vmaker/texttoimagedog/issues",
        "Source": "https://github.com/vmaker/texttoimagedog",
        "Documentation": "https://github.com/vmaker/texttoimagedog#readme",
    },
)
