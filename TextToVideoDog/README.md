# 🎬 TextToVideoDog

A comprehensive AI-powered text-to-video generation system using open-source models. Generate high-quality videos from text descriptions with various styles and customization options.

## ✨ Features

- **Text-to-Video Generation**: Convert text descriptions into video content
- **Multiple Styles**: Realistic, artistic, cartoon, anime, and cinematic styles
- **Customizable Parameters**: Control frames, FPS, resolution, inference steps, and guidance
- **Video Variations**: Generate variations of existing videos
- **Video Analysis**: Analyze video properties and statistics
- **Batch Processing**: Process multiple prompts from text, CSV, or JSON files
- **Web Interface**: User-friendly Gradio web UI
- **Command Line Interface**: Full CLI support for automation
- **Video Grid Creation**: Combine multiple videos into a grid layout
- **Audio Integration**: Add audio to generated videos

## 🚀 Quick Start

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd TextToVideoDog
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the web interface**:
   ```bash
   python gradio_interface.py
   ```

4. **Open your browser** and go to `http://localhost:7860`

### Basic Usage

#### Command Line

```bash
# Generate a simple video
python text_to_video.py --prompt "A cat walking in a garden" --output cat_video.mp4

# Generate with specific style
python text_to_video.py --prompt "A car driving at night" --style cinematic --frames 24 --fps 12

# Generate with custom parameters
python text_to_video.py --prompt "A butterfly flying" --width 512 --height 512 --steps 75 --guidance 10.0
```

#### Python API

```python
from text_to_video import TextToVideoGenerator

# Initialize generator
generator = TextToVideoGenerator()

# Generate video
output_path = generator.generate_video(
    prompt="A robot dancing in a futuristic laboratory",
    output_path="robot_dance.mp4",
    num_frames=16,
    fps=8,
    width=256,
    height=256
)

# Generate with style
output_path = generator.generate_video_with_style(
    prompt="A sunset over the ocean",
    style="artistic",
    output_path="artistic_sunset.mp4"
)
```

## 📋 Available Models

- **damo-vilab/text-to-video-ms-1.7b**: Good balance of quality and speed
- **cerspense/zeroscope_v2_XL**: High quality but slower generation
- **stabilityai/stable-video-diffusion-img2vid-xt**: Image-to-video model
- **damo-vilab/text-to-video-ms-1.7b-fp16**: FP16 version for faster inference

## 🎨 Supported Styles

- **realistic**: Photorealistic, highly detailed, professional cinematography
- **artistic**: Oil painting style, masterpiece, detailed artwork
- **cartoon**: Animated, colorful, simple cartoon style
- **anime**: Japanese animation, manga style, detailed
- **cinematic**: Movie quality, professional lighting, detailed

## ⚙️ Parameters

### Generation Parameters

- **num_frames** (8-64): Number of frames to generate (default: 16)
- **fps** (4-30): Frames per second (default: 8)
- **width/height** (128-512): Video resolution (default: 256x256)
- **num_inference_steps** (20-100): Denoising steps (default: 50)
- **guidance_scale** (1.0-20.0): Prompt adherence (default: 7.5)
- **seed**: Random seed for reproducibility

### Style Modifiers

Each style automatically adds specific modifiers to your prompt:
- Realistic: "realistic, highly detailed, professional cinematography"
- Artistic: "artistic, oil painting style, masterpiece, detailed"
- Cartoon: "cartoon style, animated, colorful, simple"
- Anime: "anime style, manga, Japanese animation, detailed"
- Cinematic: "cinematic, movie quality, professional lighting, detailed"

## 🔧 Advanced Features

### Batch Processing

Process multiple prompts from different file formats:

```bash
# Text file (one prompt per line)
python batch_processor.py prompts.txt

# CSV file with parameters
python batch_processor.py prompts.csv --prompt-column "description" --style-column "style"

# JSON file with structured data
python batch_processor.py prompts.json
```

### Video Variations

Generate variations of existing videos:

```python
variations = generator.generate_video_variations(
    base_video_path="original.mp4",
    output_dir="variations",
    num_variations=4,
    strength=0.8
)
```

### Video Analysis

Analyze video properties:

```python
analysis = generator.analyze_video("video.mp4")
print(f"Duration: {analysis['duration']}s")
print(f"Resolution: {analysis['width']}x{analysis['height']}")
print(f"FPS: {analysis['fps']}")
```

### Video Grid Creation

Create a grid of multiple videos:

```python
grid_path = generator.create_video_grid(
    video_paths=["video1.mp4", "video2.mp4", "video3.mp4", "video4.mp4"],
    output_path="video_grid.mp4",
    grid_size=(2, 2),
    fps=8
)
```

### Audio Integration

Add audio to generated videos:

```python
final_video = generator.add_audio_to_video(
    video_path="video.mp4",
    audio_path="audio.wav",
    output_path="video_with_audio.mp4"
)
```

## 📁 Project Structure

```
TextToVideoDog/
├── text_to_video.py          # Main video generation script
├── gradio_interface.py       # Web interface
├── batch_processor.py        # Batch processing utility
├── run_demo.py              # Demo script
├── requirements.txt         # Python dependencies
├── setup.py                # Package setup
├── README.md               # This file
├── .gitignore              # Git ignore rules
├── test_installation.py    # Installation test
├── install.py              # Automated installation
├── test_text_to_video.py   # Unit tests
├── run_tests.py            # Test runner
└── simple_test.py          # Simple test script
```

## 🧪 Testing

### Run All Tests

```bash
python run_tests.py --all
```

### Run Specific Test Categories

```bash
python run_tests.py --generation    # Video generation tests
python run_tests.py --analysis      # Video analysis tests
python run_tests.py --variations    # Video variations tests
python run_tests.py --grid          # Video grid tests
```

### Simple Test

```bash
python simple_test.py
```

## 🚀 Performance Tips

1. **Use GPU**: Ensure CUDA is available for faster generation
2. **Lower Resolution**: Use 256x256 for faster generation, 512x512 for quality
3. **Fewer Frames**: Start with 16 frames, increase for longer videos
4. **Optimize Steps**: Use 30-50 steps for speed, 75-100 for quality
5. **Batch Processing**: Use batch mode for multiple videos
6. **Memory Management**: Close unused generators to free memory

## 🔧 Configuration

### Environment Variables

- `CUDA_VISIBLE_DEVICES`: Specify GPU devices
- `HF_HOME`: Hugging Face cache directory
- `TORCH_HOME`: PyTorch cache directory

### Model Configuration

```python
# Use specific device
generator = TextToVideoGenerator(device="cuda:0")

# Use different model
generator = TextToVideoGenerator(model_name="cerspense/zeroscope_v2_XL")
```

## 🐛 Troubleshooting

### Common Issues

1. **Out of Memory**: Reduce resolution, frames, or use CPU
2. **Slow Generation**: Use GPU, reduce steps, or lower resolution
3. **Model Loading Error**: Check internet connection and model availability
4. **Video Playback Issues**: Ensure codec support (H.264 recommended)

### Error Messages

- **"CUDA out of memory"**: Reduce batch size or use CPU
- **"Model not found"**: Check model name and internet connection
- **"Invalid prompt"**: Ensure prompt is not empty and properly formatted

## 📊 System Requirements

### Minimum Requirements

- Python 3.8+
- 8GB RAM
- 4GB GPU VRAM (for GPU acceleration)
- 10GB free disk space

### Recommended Requirements

- Python 3.9+
- 16GB RAM
- 8GB+ GPU VRAM
- 50GB free disk space
- NVIDIA GPU with CUDA support

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Hugging Face for the diffusers library
- Model creators for the open-source video generation models
- Gradio team for the web interface framework
- PyTorch team for the deep learning framework

## 📞 Support

- **Issues**: Create an issue on GitHub
- **Discussions**: Use GitHub Discussions
- **Documentation**: Check this README and inline code comments

## 🔄 Updates

Stay updated with the latest features and improvements:

```bash
git pull origin main
pip install -r requirements.txt --upgrade
```

---

**Happy Video Generating! 🎬✨**
