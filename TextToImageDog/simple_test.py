#!/usr/bin/env python3
"""
Simple Test Script for TextToImageDog
Demonstrates how to use the system with just text input and validates image output
"""

import os
import tempfile
from text_to_image import TextToImageGenerator
from PIL import Image
import numpy as np

def validate_image_output(image_path, expected_type="image"):
    """
    Validate that an image file was generated successfully
    
    Args:
        image_path (str): Path to the image file
        expected_type (str): Type of image expected ("image" or "grid")
    
    Returns:
        dict: Validation results
    """
    results = {
        "file_exists": False,
        "file_size": 0,
        "width": 0,
        "height": 0,
        "mode": "",
        "brightness": 0,
        "contrast": 0,
        "is_valid": False
    }
    
    try:
        # Check if file exists
        if os.path.exists(image_path):
            results["file_exists"] = True
            results["file_size"] = os.path.getsize(image_path)
            
            # Load and analyze image
            image = Image.open(image_path)
            results["width"] = image.size[0]
            results["height"] = image.size[1]
            results["mode"] = image.mode
            
            # Convert to numpy for analysis
            img_array = np.array(image)
            results["brightness"] = np.mean(img_array)
            results["contrast"] = np.std(img_array)
            
            # Basic validation
            if (results["file_size"] > 0 and 
                results["width"] > 0 and 
                results["height"] > 0 and
                results["contrast"] > 0):
                results["is_valid"] = True
                
    except Exception as e:
        print(f"Error validating image: {e}")
    
    return results

def test_image_generation(text, output_path):
    """
    Test image generation with text input
    
    Args:
        text (str): Text to convert to image
        output_path (str): Path to save the image file
    
    Returns:
        dict: Test results
    """
    print(f"🎨 Testing Image Generation")
    print(f"   Text: '{text}'")
    
    try:
        # Initialize generator
        generator = TextToImageGenerator()
        
        # Generate image
        result_path = generator.generate_image(text, output_path, width=256, height=256, num_inference_steps=10)
        
        # Validate output
        validation = validate_image_output(result_path, "image")
        
        print(f"   ✅ Generated: {result_path}")
        print(f"   📊 Size: {validation['width']}x{validation['height']}")
        print(f"   📊 File size: {validation['file_size']} bytes")
        print(f"   📊 Mode: {validation['mode']}")
        print(f"   📊 Brightness: {validation['brightness']:.2f}")
        print(f"   📊 Contrast: {validation['contrast']:.2f}")
        
        return {
            "success": validation["is_valid"],
            "path": result_path,
            "validation": validation
        }
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return {"success": False, "error": str(e)}

def test_styled_image_generation(text, style, output_path):
    """
    Test styled image generation with text input
    
    Args:
        text (str): Text to convert to image
        style (str): Style to apply
        output_path (str): Path to save the image file
    
    Returns:
        dict: Test results
    """
    print(f"🎨 Testing Styled Image Generation")
    print(f"   Text: '{text}'")
    print(f"   Style: {style}")
    
    try:
        # Initialize generator
        generator = TextToImageGenerator()
        
        # Generate styled image
        result_path = generator.generate_image_with_style(text, style, output_path, 256, 256, 10, 7.5)
        
        # Validate output
        validation = validate_image_output(result_path, "image")
        
        print(f"   ✅ Generated: {result_path}")
        print(f"   📊 Size: {validation['width']}x{validation['height']}")
        print(f"   📊 File size: {validation['file_size']} bytes")
        
        return {
            "success": validation["is_valid"],
            "path": result_path,
            "validation": validation
        }
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return {"success": False, "error": str(e)}

def test_image_analysis(image_path):
    """
    Test image analysis functionality
    
    Args:
        image_path (str): Path to the image to analyze
    
    Returns:
        dict: Test results
    """
    print(f"📊 Testing Image Analysis")
    print(f"   Image: {image_path}")
    
    try:
        # Initialize generator
        generator = TextToImageGenerator()
        
        # Analyze image
        analysis = generator.analyze_image(image_path)
        
        print(f"   ✅ Analysis completed")
        print(f"   📊 Dimensions: {analysis['width']}x{analysis['height']}")
        print(f"   📊 Mode: {analysis['mode']}")
        print(f"   📊 Brightness: {analysis['brightness']:.2f}")
        print(f"   📊 Contrast: {analysis['contrast']:.2f}")
        print(f"   📊 Mean Color (RGB): {[f'{c:.1f}' for c in analysis['mean_color']]}")
        
        return {
            "success": True,
            "analysis": analysis
        }
        
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return {"success": False, "error": str(e)}

def main():
    """Main function to run comprehensive tests"""
    print("🎨 TextToImageDog Simple Test Suite")
    print("=" * 50)
    
    # Create temporary directory
    temp_dir = tempfile.mkdtemp()
    
    try:
        # Test cases
        test_cases = [
            {
                "type": "image",
                "text": "A beautiful sunset over mountains with a lake in the foreground",
                "output": "test_landscape.png"
            },
            {
                "type": "styled",
                "text": "A magical forest with glowing mushrooms and fairy lights",
                "style": "artistic",
                "output": "test_artistic.png"
            },
            {
                "type": "styled",
                "text": "A cute robot playing with a cat in a colorful garden",
                "style": "cartoon",
                "output": "test_cartoon.png"
            },
            {
                "type": "styled",
                "text": "A young warrior with flowing hair standing on a mountain peak",
                "style": "anime",
                "output": "test_anime.png"
            },
            {
                "type": "styled",
                "text": "A professional portrait of a chef in a modern kitchen",
                "style": "photographic",
                "output": "test_photographic.png"
            }
        ]
        
        results = []
        
        for i, test_case in enumerate(test_cases):
            print(f"\n📝 Test {i+1}/{len(test_cases)}")
            print("-" * 30)
            
            output_path = os.path.join(temp_dir, test_case["output"])
            
            if test_case["type"] == "image":
                result = test_image_generation(test_case["text"], output_path)
            elif test_case["type"] == "styled":
                result = test_styled_image_generation(
                    test_case["text"], 
                    test_case["style"], 
                    output_path
                )
            
            results.append(result)
            
            if result["success"]:
                print(f"   ✅ Test {i+1} PASSED")
                
                # Test image analysis for successful generations
                if "path" in result:
                    analysis_result = test_image_analysis(result["path"])
                    if analysis_result["success"]:
                        print(f"   📊 Analysis PASSED")
                    else:
                        print(f"   📊 Analysis FAILED")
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
