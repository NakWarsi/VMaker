# 🎨 TextToImageDog

AI-powered text-to-image generation using open-source models. Create stunning images from text descriptions with various artistic styles and advanced features.

## ✨ Features

- **Text-to-Image Generation**: Convert text prompts into high-quality images
- **Multiple Styles**: Realistic, artistic, cartoon, anime, and photographic styles
- **Image Variations**: Generate variations of existing images
- **Image Analysis**: Analyze image properties and statistics
- **Batch Processing**: Process multiple prompts from text, CSV, or JSON files
- **Web Interface**: User-friendly Gradio web interface
- **Command Line Tools**: Full command-line support for automation
- **Multiple Models**: Support for various Stable Diffusion models

## 🚀 Quick Start

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd TextToImageDog
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```bash
   python test_installation.py
   ```

### Basic Usage

#### Command Line

Generate a simple image:
```bash
python text_to_image.py --prompt "A beautiful sunset over mountains" --output sunset.png
```

Generate with specific style:
```bash
python text_to_image.py --prompt "A magical forest" --style artistic --output forest.png
```

#### Python API

```python
from text_to_image import TextToImageGenerator

# Initialize generator
generator = TextToImageGenerator()

# Generate image
result_path = generator.generate_image(
    prompt="A majestic lion in the African savanna",
    output_path="lion.png",
    width=512,
    height=512
)

# Generate with style
result_path = generator.generate_image_with_style(
    prompt="A dreamy forest with floating lanterns",
    style="artistic",
    output_path="forest_artistic.png"
)
```

#### Web Interface

Launch the Gradio web interface:
```bash
python gradio_interface.py
```

Then open your browser to `http://localhost:7860`

## 📋 Available Models

- `runwayml/stable-diffusion-v1-5` (default)
- `stabilityai/stable-diffusion-2-1`
- `CompVis/stable-diffusion-v1-4`

## 🎨 Supported Styles

- **Realistic**: High-quality, photorealistic images
- **Artistic**: Oil painting, masterpiece style
- **Cartoon**: Animated, colorful cartoon style
- **Anime**: Japanese manga/anime style
- **Photographic**: Professional photography style

## 🔧 Advanced Features

### Image Variations

Generate variations of an existing image:

```python
variations = generator.generate_image_variations(
    base_image_path="input.png",
    output_dir="variations",
    num_variations=4,
    strength=0.8
)
```

### Image Analysis

Analyze generated images:

```python
analysis = generator.analyze_image("image.png")
print(f"Dimensions: {analysis['width']}x{analysis['height']}")
print(f"Brightness: {analysis['brightness']:.2f}")
print(f"Contrast: {analysis['contrast']:.2f}")
```

### Batch Processing

Process multiple prompts from a text file:

```bash
python batch_processor.py prompts.txt --style artistic --output-dir batch_output
```

Process CSV file with parameters:

```bash
python batch_processor.py prompts.csv --prompt-column description
```

### Image Grid Creation

Create a grid of multiple images:

```python
grid_path = generator.create_image_grid(
    image_paths=["img1.png", "img2.png", "img3.png", "img4.png"],
    output_path="grid.png",
    grid_size=(2, 2),
    image_size=(256, 256)
)
```

## 📁 Project Structure

```
TextToImageDog/
├── text_to_image.py          # Main text-to-image generation script
├── gradio_interface.py       # Web interface using Gradio
├── batch_processor.py        # Batch processing for multiple prompts
├── run_demo.py              # Quick demo and testing script
├── requirements.txt          # Python dependencies
├── setup.py                 # Package setup script
├── install.py               # Automated installation script
├── test_installation.py     # Installation verification
├── test_text_to_image.py    # Unit tests
├── run_tests.py             # Test runner
├── simple_test.py           # Simple validation tests
├── README.md                # This file
└── .gitignore              # Git ignore file
```

## 🧪 Testing

Run the test suite:

```bash
# Run all tests
python run_tests.py

# Run specific test categories
python run_tests.py --test speech
python run_tests.py --test music
python run_tests.py --test analysis

# Run quick validation test
python simple_test.py
```

## 📊 Performance Tips

1. **GPU Usage**: Use CUDA-enabled GPU for faster generation
2. **Memory Management**: Adjust image size based on available memory
3. **Batch Processing**: Use batch processing for multiple images
4. **Model Selection**: Choose appropriate model for your use case
5. **Parameter Tuning**: Experiment with guidance scale and inference steps

## 🔧 Configuration

### Environment Variables

- `CUDA_VISIBLE_DEVICES`: Specify GPU devices to use
- `HF_HOME`: Set Hugging Face cache directory
- `TORCH_HOME`: Set PyTorch cache directory

### Model Parameters

- **Guidance Scale**: Controls adherence to prompt (7.5-15.0 recommended)
- **Inference Steps**: More steps = higher quality but slower (30-70 recommended)
- **Seed**: Use for reproducible results
- **Image Size**: Larger images require more memory

## 🐛 Troubleshooting

### Common Issues

1. **Out of Memory**: Reduce image size or use CPU
2. **Model Loading**: Check internet connection for model download
3. **CUDA Issues**: Install appropriate CUDA version
4. **Dependencies**: Ensure all requirements are installed

### Getting Help

1. Check the logs for detailed error messages
2. Verify your installation with `python test_installation.py`
3. Run the demo script to test basic functionality
4. Check system requirements and dependencies

## 📈 Examples

### Basic Prompts

- "A majestic lion in the African savanna at golden hour"
- "A dreamy forest with floating lanterns and magical creatures"
- "A cute robot playing with a cat in a colorful garden"
- "A young warrior with flowing hair standing on a mountain peak"
- "A professional portrait of a chef in a modern kitchen"

### Advanced Prompts

- "A cyberpunk cityscape at night with neon lights and flying cars, highly detailed, 4k"
- "A serene lake surrounded by autumn trees, oil painting style, masterpiece"
- "A futuristic spaceship interior with holographic displays, cinematic lighting"
- "A magical library with floating books and ancient scrolls, fantasy art style"

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- [Stable Diffusion](https://github.com/CompVis/stable-diffusion) by CompVis
- [Diffusers](https://github.com/huggingface/diffusers) by Hugging Face
- [Gradio](https://github.com/gradio-app/gradio) for the web interface

## 📞 Support

For support and questions:
- Create an issue on GitHub
- Check the documentation
- Run the test scripts to verify your setup

---

**Happy Image Generation! 🎨✨**
