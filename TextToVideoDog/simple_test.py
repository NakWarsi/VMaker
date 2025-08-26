#!/usr/bin/env python3
"""
Simple test script for TextToVideoDog
Quick validation of the text-to-video generation functionality
"""

import os
import sys
from text_to_video import TextToVideoGenerator

def _validate_video_file(file_path):
    """Validate generated video file"""
    if not os.path.exists(file_path):
        return False, "File does not exist"
    
    file_size = os.path.getsize(file_path)
    if file_size == 0:
        return False, "File is empty"
    
    if file_size < 1000:  # Less than 1KB
        return False, "File too small to be a valid video"
    
    return True, f"Valid video file ({file_size} bytes)"

def main():
    """Run simple tests"""
    print("🎬 TextToVideoDog Simple Test")
    print("=" * 40)
    
    # Test cases
    test_cases = [
        {
            "name": "Basic Video Generation",
            "prompt": "A cat walking in a garden",
            "style": "realistic",
            "frames": 16,
            "fps": 8,
            "width": 256,
            "height": 256,
            "steps": 30,
            "guidance": 7.5
        },
        {
            "name": "Artistic Style Video",
            "prompt": "A sunset over the ocean",
            "style": "artistic",
            "frames": 16,
            "fps": 8,
            "width": 256,
            "height": 256,
            "steps": 30,
            "guidance": 7.5
        },
        {
            "name": "Cartoon Style Video",
            "prompt": "A robot dancing",
            "style": "cartoon",
            "frames": 16,
            "fps": 8,
            "width": 256,
            "height": 256,
            "steps": 30,
            "guidance": 7.5
        },
        {
            "name": "Anime Style Video",
            "prompt": "A butterfly flying",
            "style": "anime",
            "frames": 16,
            "fps": 8,
            "width": 256,
            "height": 256,
            "steps": 30,
            "guidance": 7.5
        },
        {
            "name": "Cinematic Style Video",
            "prompt": "A car driving at night",
            "style": "cinematic",
            "frames": 16,
            "fps": 8,
            "width": 256,
            "height": 256,
            "steps": 30,
            "guidance": 7.5
        }
    ]
    
    try:
        # Initialize generator
        print("🚀 Initializing TextToVideoGenerator...")
        generator = TextToVideoGenerator()
        print("✅ Generator initialized successfully!")
        
        # Create output directory
        os.makedirs("test_outputs", exist_ok=True)
        
        # Run test cases
        results = []
        for i, test_case in enumerate(test_cases, 1):
            print(f"\n🎥 Test {i}: {test_case['name']}")
            print(f"   Prompt: {test_case['prompt']}")
            print(f"   Style: {test_case['style']}")
            
            try:
                # Generate filename
                safe_name = test_case['name'].lower().replace(' ', '_')
                output_path = f"test_outputs/test_{i}_{safe_name}.mp4"
                
                # Generate video
                if test_case['style'] == "realistic":
                    output_path = generator.generate_video(
                        prompt=test_case['prompt'],
                        output_path=output_path,
                        num_frames=test_case['frames'],
                        fps=test_case['fps'],
                        width=test_case['width'],
                        height=test_case['height'],
                        num_inference_steps=test_case['steps'],
                        guidance_scale=test_case['guidance']
                    )
                else:
                    output_path = generator.generate_video_with_style(
                        prompt=test_case['prompt'],
                        style=test_case['style'],
                        output_path=output_path,
                        num_frames=test_case['frames'],
                        fps=test_case['fps'],
                        width=test_case['width'],
                        height=test_case['height'],
                        num_inference_steps=test_case['steps'],
                        guidance_scale=test_case['guidance']
                    )
                
                # Validate output
                is_valid, message = _validate_video_file(output_path)
                
                if is_valid:
                    print(f"   ✅ Success: {message}")
                    
                    # Analyze video
                    try:
                        analysis = generator.analyze_video(output_path)
                        print(f"   📊 Analysis: {analysis['duration']:.2f}s, {analysis['width']}x{analysis['height']}, {analysis['fps']}fps")
                    except Exception as e:
                        print(f"   ⚠️  Analysis failed: {e}")
                    
                    results.append({
                        "test": test_case['name'],
                        "status": "success",
                        "output": output_path,
                        "message": message
                    })
                else:
                    print(f"   ❌ Validation failed: {message}")
                    results.append({
                        "test": test_case['name'],
                        "status": "failed",
                        "output": output_path,
                        "message": message
                    })
                
            except Exception as e:
                print(f"   ❌ Generation failed: {e}")
                results.append({
                    "test": test_case['name'],
                    "status": "error",
                    "output": None,
                    "message": str(e)
                })
        
        # Summary
        print("\n" + "=" * 40)
        print("📊 Test Summary:")
        
        successful = sum(1 for r in results if r['status'] == 'success')
        failed = sum(1 for r in results if r['status'] == 'failed')
        errors = sum(1 for r in results if r['status'] == 'error')
        
        print(f"✅ Successful: {successful}")
        print(f"❌ Failed: {failed}")
        print(f"⚠️  Errors: {errors}")
        print(f"📈 Success Rate: {successful/len(results)*100:.1f}%")
        
        if successful > 0:
            print("\n🎉 TextToVideoDog is working!")
            print("📁 Check the 'test_outputs' directory for generated videos")
            return 0
        else:
            print("\n❌ TextToVideoDog test failed!")
            return 1
        
    except Exception as e:
        print(f"❌ Test setup failed: {e}")
        return 1

if __name__ == "__main__":
    exit(main())
