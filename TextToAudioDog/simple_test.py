#!/usr/bin/env python3
"""
Simple Test Script for TextToAudioDog
Demonstrates how to use the system with just text input and validates audio output
"""

import os
import tempfile
from text_to_audio import TextToAudioGenerator
import librosa
import numpy as np

def validate_audio_output(audio_path, expected_type="audio"):
    """
    Validate that an audio file was generated successfully
    
    Args:
        audio_path (str): Path to the audio file
        expected_type (str): Type of audio expected ("speech" or "music")
    
    Returns:
        dict: Validation results
    """
    results = {
        "file_exists": False,
        "file_size": 0,
        "duration": 0,
        "sample_rate": 0,
        "rms_energy": 0,
        "is_valid": False
    }
    
    try:
        # Check if file exists
        if os.path.exists(audio_path):
            results["file_exists"] = True
            results["file_size"] = os.path.getsize(audio_path)
            
            # Load and analyze audio
            audio, sr = librosa.load(audio_path)
            results["sample_rate"] = sr
            results["duration"] = len(audio) / sr
            results["rms_energy"] = np.sqrt(np.mean(audio**2))
            
            # Basic validation
            if (results["file_size"] > 0 and 
                results["duration"] > 0.1 and 
                results["rms_energy"] > 0.001):
                results["is_valid"] = True
                
    except Exception as e:
        print(f"Error validating audio: {e}")
    
    return results

def test_speech_generation(text, output_path):
    """
    Test speech generation with text input
    
    Args:
        text (str): Text to convert to speech
        output_path (str): Path to save the audio file
    
    Returns:
        dict: Test results
    """
    print(f"🎤 Testing Speech Generation")
    print(f"   Text: '{text}'")
    
    try:
        # Initialize generator
        generator = TextToAudioGenerator()
        
        # Generate speech
        result_path = generator.generate_speech(text, output_path)
        
        # Validate output
        validation = validate_audio_output(result_path, "speech")
        
        print(f"   ✅ Generated: {result_path}")
        print(f"   📊 Duration: {validation['duration']:.2f}s")
        print(f"   📊 File size: {validation['file_size']} bytes")
        print(f"   📊 Sample rate: {validation['sample_rate']} Hz")
        print(f"   📊 RMS energy: {validation['rms_energy']:.4f}")
        
        return {
            "success": validation["is_valid"],
            "path": result_path,
            "validation": validation
        }
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return {"success": False, "error": str(e)}

def test_music_generation(text, duration, output_path):
    """
    Test music generation with text input
    
    Args:
        text (str): Text description of music to generate
        duration (int): Duration in seconds
        output_path (str): Path to save the audio file
    
    Returns:
        dict: Test results
    """
    print(f"🎼 Testing Music Generation")
    print(f"   Description: '{text}'")
    print(f"   Duration: {duration}s")
    
    try:
        # Initialize generator
        generator = TextToAudioGenerator()
        
        # Generate music
        result_path = generator.generate_music_from_text(text, output_path, duration)
        
        # Validate output
        validation = validate_audio_output(result_path, "music")
        
        print(f"   ✅ Generated: {result_path}")
        print(f"   📊 Duration: {validation['duration']:.2f}s")
        print(f"   📊 File size: {validation['file_size']} bytes")
        print(f"   📊 Sample rate: {validation['sample_rate']} Hz")
        print(f"   📊 RMS energy: {validation['rms_energy']:.4f}")
        
        return {
            "success": validation["is_valid"],
            "path": result_path,
            "validation": validation
        }
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return {"success": False, "error": str(e)}

def test_emotional_speech(text, emotion, output_path):
    """
    Test emotional speech generation
    
    Args:
        text (str): Text to convert to speech
        emotion (str): Emotion to apply
        output_path (str): Path to save the audio file
    
    Returns:
        dict: Test results
    """
    print(f"😊 Testing Emotional Speech Generation")
    print(f"   Text: '{text}'")
    print(f"   Emotion: {emotion}")
    
    try:
        # Initialize generator
        generator = TextToAudioGenerator()
        
        # Generate emotional speech
        result_path = generator.generate_audio_with_emotion(text, emotion, output_path)
        
        # Validate output
        validation = validate_audio_output(result_path, "speech")
        
        print(f"   ✅ Generated: {result_path}")
        print(f"   📊 Duration: {validation['duration']:.2f}s")
        print(f"   📊 File size: {validation['file_size']} bytes")
        
        return {
            "success": validation["is_valid"],
            "path": result_path,
            "validation": validation
        }
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return {"success": False, "error": str(e)}

def main():
    """Main function to run comprehensive tests"""
    print("🎵 TextToAudioDog Simple Test Suite")
    print("=" * 50)
    
    # Create temporary directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Test cases
        test_cases = [
            {
                "type": "speech",
                "text": "Hello! This is a test of the AI speech generation system.",
                "output": "test_speech.wav"
            },
            {
                "type": "music",
                "text": "happy upbeat music with cheerful melodies",
                "duration": 5,
                "output": "test_happy_music.wav"
            },
            {
                "type": "music",
                "text": "sad melancholic melody with slow tempo",
                "duration": 8,
                "output": "test_sad_music.wav"
            },
            {
                "type": "music",
                "text": "energetic electronic dance music with fast beats",
                "duration": 10,
                "output": "test_energetic_music.wav"
            },
            {
                "type": "emotion",
                "text": "This is a test of emotional speech generation.",
                "emotion": "happy",
                "output": "test_emotional_speech.wav"
            }
        ]
        
        results = []
        
        for i, test_case in enumerate(test_cases):
            print(f"\n📝 Test {i+1}/{len(test_cases)}")
            print("-" * 30)
            
            output_path = os.path.join(temp_dir, test_case["output"])
            
            if test_case["type"] == "speech":
                result = test_speech_generation(test_case["text"], output_path)
            elif test_case["type"] == "music":
                result = test_music_generation(
                    test_case["text"], 
                    test_case["duration"], 
                    output_path
                )
            elif test_case["type"] == "emotion":
                result = test_emotional_speech(
                    test_case["text"], 
                    test_case["emotion"], 
                    output_path
                )
            
            results.append(result)
            
            if result["success"]:
                print(f"   ✅ Test {i+1} PASSED")
            else:
                print(f"   ❌ Test {i+1} FAILED")
        
        # Summary
        print(f"\n📊 Test Summary")
        print("=" * 30)
        
        passed = sum(1 for r in results if r["success"])
        total = len(results)
        
        print(f"Total tests: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Success rate: {(passed/total)*100:.1f}%")
        
        if passed == total:
            print("🎉 All tests passed!")
            return True
        else:
            print("❌ Some tests failed")
            return False
            
    except Exception as e:
        print(f"❌ Test suite failed: {e}")
        return False
        
    finally:
        # Clean up temporary files
        print(f"\n🧹 Cleaning up temporary files...")
        for file in os.listdir(temp_dir):
            try:
                os.remove(os.path.join(temp_dir, file))
                print(f"   Deleted: {file}")
            except Exception as e:
                print(f"   Error deleting {file}: {e}")
        
        try:
            os.rmdir(temp_dir)
            print(f"   Deleted temporary directory")
        except Exception as e:
            print(f"   Error deleting temp directory: {e}")

if __name__ == "__main__":
    success = main()
    exit(0 if success else 1)
