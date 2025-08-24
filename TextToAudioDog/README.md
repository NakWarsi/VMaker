# 🎵 AI Text-to-Audio Generator

A powerful AI-based text-to-audio generation system that converts text input into high-quality speech and music using open-source machine learning models.

## ✨ Features

- **Text-to-Speech**: Convert text to natural-sounding speech with multiple voice models
- **Emotional Speech**: Generate speech with different emotions (happy, sad, angry, neutral)
- **Text-to-Music**: Create music from text descriptions using AudioCraft
- **Batch Processing**: Process multiple texts and generate audio files in bulk
- **Web Interface**: User-friendly Gradio web interface for easy interaction
- **Audio Analysis**: Analyze generated audio files with detailed metrics
- **Multiple Formats**: Support for TXT, CSV, and JSON input files

## 🚀 Quick Start

### Installation

1. **Clone the repository and navigate to the TextToAudioDog directory:**
   ```bash
   cd TextToAudioDog
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Optional: Install AudioCraft for music generation:**
   ```bash
   pip install audiocraft
   ```

### Basic Usage

#### Command Line Interface

**Generate speech from text:**
```bash
python text_to_audio.py --text "Hello, this is a test of the AI audio system!" --output speech.wav
```

**Generate speech with emotion:**
```bash
python text_to_audio.py --text "Congratulations on your success!" --emotion happy --output happy_speech.wav
```

**Generate music from description:**
```bash
python text_to_audio.py --text "A peaceful piano melody with soft strings" --generate-music --duration 15 --output music.wav
```

#### Web Interface

Launch the user-friendly web interface:
```bash
python gradio_interface.py
```

Then open your browser to `http://localhost:7860`

#### Demo Script

Run a quick demonstration:
```bash
python run_demo.py
```

For interactive demo:
```bash
python run_demo.py --interactive
```

#### Batch Processing

Create sample input files:
```bash
python batch_processor.py --create-samples
```

Process a text file:
```bash
python batch_processor.py --input sample_texts.txt --format txt --emotion neutral
```

Process music descriptions:
```bash
python batch_processor.py --input sample_music.txt --music --duration 10
```

## 📁 Project Structure

```
TextToAudioDog/
├── text_to_audio.py          # Main text-to-audio generation script
├── gradio_interface.py       # Web interface using Gradio
├── batch_processor.py        # Batch processing for multiple files
├── run_demo.py              # Demo and interactive scripts
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── demo_output/            # Demo generated files
├── interactive_output/     # Interactive demo files
└── batch_output/          # Batch processing output
    ├── speech/            # Generated speech files
    ├── music/             # Generated music files
    └── logs/              # Processing logs and results
```

## 🤖 Available Models

### Text-to-Speech Models
- **facebook/mms-tts-eng**: High-quality English TTS (default)
- **microsoft/speecht5_tts**: Microsoft's SpeechT5 model
- **facebook/fastspeech2-en-ljspeech**: FastSpeech2 model

### Music Generation
- **AudioCraft MusicGen**: Text-to-music generation (requires AudioCraft installation)

## 🎛️ Advanced Usage

### Python API

```python
from text_to_audio import TextToAudioGenerator

# Initialize generator
generator = TextToAudioGenerator(model_name="facebook/mms-tts-eng")

# Generate speech
audio_path = generator.generate_speech("Hello world!", "output.wav")

# Generate emotional speech
audio_path = generator.generate_audio_with_emotion(
    "I'm excited about this!", "happy", "excited.wav"
)

# Generate music
music_path = generator.generate_music_from_text(
    "A relaxing ambient track", "ambient.wav", 20
)

# Analyze audio
analysis = generator.analyze_audio(audio_path)
print(f"Duration: {analysis['duration']:.2f}s")
```

### Batch Processing API

```python
from batch_processor import BatchAudioProcessor

# Initialize processor
processor = BatchAudioProcessor("facebook/mms-tts-eng", "my_output")

# Process text file
results = processor.process_text_file("my_texts.txt", "txt", "happy")

# Process music descriptions
music_results = processor.process_music_descriptions([
    "A peaceful piano melody",
    "Upbeat electronic music"
], 15)
```

## 📊 Output Analysis

The system provides detailed analysis of generated audio files:

- **Duration**: Length of the audio in seconds
- **RMS Energy**: Root Mean Square energy level
- **Spectral Centroid**: Average frequency of the audio
- **Status**: Success/failure status with error details

## 🔧 Configuration

### Model Selection
Choose different TTS models based on your needs:
- `facebook/mms-tts-eng`: Best overall quality
- `microsoft/speecht5_tts`: Good for multilingual support
- `facebook/fastspeech2-en-ljspeech`: Faster generation

### Device Configuration
The system automatically detects and uses:
- CUDA GPU if available (faster processing)
- CPU if no GPU is available

### Output Formats
- **Audio**: WAV format (22050 Hz sample rate by default)
- **Logs**: CSV and JSON formats for batch processing results

## 🛠️ Troubleshooting

### Common Issues

1. **Model Loading Errors**
   - Ensure you have a stable internet connection for model downloads
   - Check available disk space (models can be several GB)

2. **AudioCraft Not Available**
   - Install AudioCraft: `pip install audiocraft`
   - Music generation will be skipped if not available

3. **CUDA Out of Memory**
   - Use CPU instead: Set device to "cpu" in the generator
   - Reduce batch size for batch processing

4. **Audio Quality Issues**
   - Try different TTS models
   - Adjust text length and complexity
   - Check audio file permissions

### Performance Tips

- Use GPU for faster processing
- Process shorter texts for better quality
- Use batch processing for multiple files
- Close other applications to free up memory

## 📝 Examples

### Speech Examples

**Neutral:**
```bash
python text_to_audio.py --text "Welcome to our AI audio generation system." --emotion neutral
```

**Happy:**
```bash
python text_to_audio.py --text "Congratulations! You've successfully created amazing audio!" --emotion happy
```

**Sad:**
```bash
python text_to_audio.py --text "I'm sorry to hear about your loss." --emotion sad
```

**Angry:**
```bash
python text_to_audio.py --text "This is completely unacceptable behavior!" --emotion angry
```

### Music Examples

**Ambient:**
```bash
python text_to_audio.py --text "A relaxing ambient track with nature sounds" --generate-music --duration 20
```

**Electronic:**
```bash
python text_to_audio.py --text "Upbeat electronic dance music with heavy bass" --generate-music --duration 15
```

**Classical:**
```bash
python text_to_audio.py --text "Classical orchestral piece with dramatic crescendos" --generate-music --duration 30
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project uses open-source models and libraries. Please check individual model licenses for specific usage terms.

## 🙏 Acknowledgments

- **Hugging Face** for providing the TTS models
- **Facebook Research** for the MMS-TTS and AudioCraft models
- **Microsoft** for the SpeechT5 model
- **Gradio** for the web interface framework

## 📞 Support

For issues and questions:
1. Check the troubleshooting section
2. Review the examples
3. Open an issue on the repository

---

**Happy Audio Generation! 🎵**
