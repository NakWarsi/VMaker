#!/usr/bin/env python3
"""
Demo Script for Text-to-Audio Generation
Quick demonstration of the AI-based audio generation capabilities
"""

import os
import sys
from text_to_audio import TextToAudioGenerator
import time

def run_demo():
    """Run a demonstration of the text-to-audio generation"""
    
    print("🎵 AI Text-to-Audio Generation Demo")
    print("=" * 50)
    
    # Initialize the generator
    print("Initializing AI models...")
    try:
        generator = TextToAudioGenerator()
        print("✅ Models loaded successfully!")
    except Exception as e:
        print(f"❌ Error loading models: {e}")
        return
    
    # Demo texts with different emotions
    demo_texts = [
        ("Welcome to the AI audio generation system!", "neutral"),
        ("Congratulations! You've successfully created amazing audio!", "happy"),
        ("I'm sorry to hear about your loss.", "sad"),
        ("This is completely unacceptable behavior!", "angry")
    ]
    
    # Create output directory
    os.makedirs("demo_output", exist_ok=True)
    
    print("\n🎤 Generating speech with different emotions...")
    for i, (text, emotion) in enumerate(demo_texts, 1):
        print(f"\n{i}. Generating '{emotion}' speech...")
        print(f"   Text: {text}")
        
        output_path = f"demo_output/speech_{emotion}_{i}.wav"
        
        try:
            result_path = generator.generate_audio_with_emotion(text, emotion, output_path)
            
            # Analyze the generated audio
            analysis = generator.analyze_audio(result_path)
            
            print(f"   ✅ Generated: {result_path}")
            print(f"   📊 Duration: {analysis['duration']:.2f}s")
            print(f"   📊 RMS Energy: {analysis['rms_energy']:.4f}")
            
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    # Demo music generation
    print("\n🎼 Testing music generation...")
    music_descriptions = [
        "A peaceful piano melody with soft strings in the background",
        "Upbeat electronic dance music with heavy bass"
    ]
    
    for i, description in enumerate(music_descriptions, 1):
        print(f"\n{i}. Generating music...")
        print(f"   Description: {description}")
        
        output_path = f"demo_output/music_{i}.wav"
        
        try:
            result_path = generator.generate_music_from_text(description, output_path, 10)
            
            if result_path:
                print(f"   ✅ Generated: {result_path}")
            else:
                print("   ⚠️  Music generation not available (AudioCraft not installed)")
                
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Demo completed!")
    print("📁 Check the 'demo_output' directory for generated audio files")
    print("\nTo run the web interface, use: python gradio_interface.py")
    print("To process batch files, use: python batch_processor.py --create-samples")

def interactive_demo():
    """Interactive demo where user can input their own text"""
    
    print("🎵 Interactive Text-to-Audio Demo")
    print("=" * 50)
    
    # Initialize the generator
    print("Initializing AI models...")
    try:
        generator = TextToAudioGenerator()
        print("✅ Models loaded successfully!")
    except Exception as e:
        print(f"❌ Error loading models: {e}")
        return
    
    os.makedirs("interactive_output", exist_ok=True)
    
    while True:
        print("\n" + "-" * 30)
        print("Choose an option:")
        print("1. Generate speech")
        print("2. Generate music")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == "1":
            # Speech generation
            text = input("Enter text to convert to speech: ").strip()
            if not text:
                print("Please enter some text.")
                continue
            
            print("\nAvailable emotions:")
            emotions = ["neutral", "happy", "sad", "angry"]
            for i, emotion in enumerate(emotions, 1):
                print(f"{i}. {emotion}")
            
            emotion_choice = input("Choose emotion (1-4, default=1): ").strip()
            emotion = emotions[int(emotion_choice) - 1] if emotion_choice.isdigit() and 1 <= int(emotion_choice) <= 4 else "neutral"
            
            output_path = f"interactive_output/speech_{int(time.time())}.wav"
            
            try:
                print(f"\nGenerating {emotion} speech...")
                result_path = generator.generate_audio_with_emotion(text, emotion, output_path)
                analysis = generator.analyze_audio(result_path)
                
                print(f"✅ Generated: {result_path}")
                print(f"📊 Duration: {analysis['duration']:.2f}s")
                
            except Exception as e:
                print(f"❌ Error: {e}")
        
        elif choice == "2":
            # Music generation
            description = input("Describe the music you want to generate: ").strip()
            if not description:
                print("Please enter a description.")
                continue
            
            duration = input("Enter duration in seconds (default=10): ").strip()
            duration = int(duration) if duration.isdigit() else 10
            
            output_path = f"interactive_output/music_{int(time.time())}.wav"
            
            try:
                print(f"\nGenerating music...")
                result_path = generator.generate_music_from_text(description, output_path, duration)
                
                if result_path:
                    print(f"✅ Generated: {result_path}")
                else:
                    print("⚠️  Music generation not available (AudioCraft not installed)")
                    
            except Exception as e:
                print(f"❌ Error: {e}")
        
        elif choice == "3":
            print("👋 Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

def main():
    """Main function"""
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_demo()
    else:
        run_demo()

if __name__ == "__main__":
    main()
