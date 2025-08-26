#!/usr/bin/env python3
"""
Demo Script for Text-to-Video Generation
Quick demonstration of the TextToVideoGenerator functionality
"""

import os
import sys
from text_to_video import TextToVideoGenerator

def main():
    """Run a quick demo of text-to-video generation"""
    print("🎬 Text-to-Video Generator Demo")
    print("=" * 40)
    
    # Demo prompts
    demo_prompts = [
        "A cat walking in a garden with flowers",
        "A car driving through a city at night",
        "A butterfly flying over a meadow",
        "A robot dancing in a futuristic laboratory",
        "A sunset over the ocean with waves"
    ]
    
    # Demo styles
    demo_styles = ["realistic", "artistic", "cartoon", "anime", "cinematic"]
    
    try:
        # Initialize generator
        print("🚀 Initializing Text-to-Video generator...")
        generator = TextToVideoGenerator()
        print("✅ Generator initialized successfully!")
        
        # Create output directory
        os.makedirs("demo_output", exist_ok=True)
        
        # Run demo with first prompt
        print(f"\n🎥 Generating demo video...")
        print(f"Prompt: {demo_prompts[0]}")
        print(f"Style: {demo_styles[0]}")
        
        output_path = generator.generate_video_with_style(
            prompt=demo_prompts[0],
            style=demo_styles[0],
            output_path="demo_output/demo_video.mp4",
            num_frames=16,
            fps=8,
            width=256,
            height=256,
            num_inference_steps=30,  # Reduced for demo
            guidance_scale=7.5
        )
        
        print(f"✅ Demo video generated: {output_path}")
        
        # Analyze the generated video
        print(f"\n📊 Analyzing generated video...")
        analysis = generator.analyze_video(output_path)
        
        print(f"Video Analysis:")
        print(f"  Duration: {analysis['duration']:.2f} seconds")
        print(f"  FPS: {analysis['fps']}")
        print(f"  Resolution: {analysis['width']}x{analysis['height']}")
        print(f"  Total Frames: {analysis['num_frames']}")
        print(f"  Brightness: {analysis['brightness']:.2f}")
        print(f"  Contrast: {analysis['contrast']:.2f}")
        
        # Interactive mode
        print(f"\n🎮 Interactive Mode")
        print("Enter your own prompts (or 'quit' to exit):")
        
        while True:
            try:
                user_prompt = input("\nEnter prompt: ").strip()
                
                if user_prompt.lower() in ['quit', 'exit', 'q']:
                    break
                
                if not user_prompt:
                    print("Please enter a valid prompt!")
                    continue
                
                # Get style from user
                print("\nAvailable styles:")
                for i, style in enumerate(demo_styles, 1):
                    print(f"  {i}. {style}")
                
                try:
                    style_choice = int(input("Choose style (1-5): ")) - 1
                    if 0 <= style_choice < len(demo_styles):
                        selected_style = demo_styles[style_choice]
                    else:
                        selected_style = "realistic"
                        print("Invalid choice, using 'realistic' style")
                except ValueError:
                    selected_style = "realistic"
                    print("Invalid input, using 'realistic' style")
                
                # Generate video
                print(f"\n🎥 Generating video with style: {selected_style}")
                safe_prompt = "".join(c for c in user_prompt if c.isalnum() or c in (' ', '-', '_')).rstrip()
                safe_prompt = safe_prompt[:30]  # Limit length
                
                output_path = generator.generate_video_with_style(
                    prompt=user_prompt,
                    style=selected_style,
                    output_path=f"demo_output/user_video_{safe_prompt}.mp4",
                    num_frames=16,
                    fps=8,
                    width=256,
                    height=256,
                    num_inference_steps=30,
                    guidance_scale=7.5
                )
                
                print(f"✅ Video generated: {output_path}")
                
                # Quick analysis
                analysis = generator.analyze_video(output_path)
                print(f"  Duration: {analysis['duration']:.2f}s, Resolution: {analysis['width']}x{analysis['height']}")
                
            except KeyboardInterrupt:
                print("\n\n👋 Demo ended by user")
                break
            except Exception as e:
                print(f"❌ Error: {e}")
                continue
        
        print(f"\n🎉 Demo completed!")
        print(f"📁 Check the 'demo_output' directory for generated videos")
        
    except Exception as e:
        print(f"❌ Error in demo: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
