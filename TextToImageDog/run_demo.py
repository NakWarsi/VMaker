#!/usr/bin/env python3
"""
Quick Demo Script for Text-to-Image Generation
Simple script to demonstrate the text-to-image functionality
"""

import os
import tempfile
from text_to_image import TextToImageGenerator
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def run_demo():
    """Run a quick demo of the text-to-image generation"""
    print("🎨 Text-to-Image Generation Demo")
    print("=" * 50)
    
    try:
        # Initialize generator
        print("🔄 Initializing Text-to-Image generator...")
        generator = TextToImageGenerator()
        print("✅ Generator initialized successfully!")
        
        # Demo prompts
        demo_prompts = [
            {
                "prompt": "A beautiful sunset over mountains with a lake in the foreground",
                "style": "realistic",
                "description": "Realistic landscape"
            },
            {
                "prompt": "A magical forest with glowing mushrooms and fairy lights",
                "style": "artistic",
                "description": "Artistic fantasy scene"
            },
            {
                "prompt": "A cute robot playing with a cat in a colorful garden",
                "style": "cartoon",
                "description": "Cartoon style scene"
            }
        ]
        
        # Create temporary directory for outputs
        temp_dir = tempfile.mkdtemp()
        print(f"📁 Using temporary directory: {temp_dir}")
        
        # Generate images
        generated_images = []
        
        for i, demo in enumerate(demo_prompts):
            print(f"\n🎨 Generating image {i+1}/3: {demo['description']}")
            print(f"   Prompt: {demo['prompt']}")
            print(f"   Style: {demo['style']}")
            
            # Generate filename
            filename = f"demo_{i+1}_{demo['style']}.png"
            output_path = os.path.join(temp_dir, filename)
            
            try:
                # Generate image
                if demo['style'] != "realistic":
                    result_path = generator.generate_image_with_style(
                        demo['prompt'], demo['style'], output_path, 512, 512, 30, 7.5
                    )
                else:
                    result_path = generator.generate_image(
                        demo['prompt'], output_path, 512, 512, 30, 7.5
                    )
                
                # Analyze the generated image
                analysis = generator.analyze_image(result_path)
                
                generated_images.append({
                    'path': result_path,
                    'prompt': demo['prompt'],
                    'style': demo['style'],
                    'analysis': analysis
                })
                
                print(f"   ✅ Generated: {filename}")
                print(f"   📊 Size: {analysis['width']}x{analysis['height']}")
                print(f"   📊 Brightness: {analysis['brightness']:.2f}")
                
            except Exception as e:
                print(f"   ❌ Error: {e}")
        
        # Summary
        print(f"\n📊 Demo Summary:")
        print(f"Generated images: {len(generated_images)}/{len(demo_prompts)}")
        
        if generated_images:
            print(f"\n🎉 Demo completed successfully!")
            print(f"Generated images saved in: {temp_dir}")
            print(f"Files:")
            for img in generated_images:
                print(f"  - {os.path.basename(img['path'])}")
        else:
            print(f"\n❌ No images were generated successfully.")
        
        return len(generated_images) == len(demo_prompts)
        
    except Exception as e:
        print(f"❌ Demo failed: {e}")
        return False

def interactive_demo():
    """Run an interactive demo where user can input prompts"""
    print("🎨 Interactive Text-to-Image Demo")
    print("=" * 50)
    
    try:
        # Initialize generator
        print("🔄 Initializing Text-to-Image generator...")
        generator = TextToImageGenerator()
        print("✅ Generator initialized successfully!")
        
        # Available styles
        styles = ["realistic", "artistic", "cartoon", "anime", "photographic"]
        
        while True:
            print(f"\n📝 Enter your image prompt (or 'quit' to exit):")
            prompt = input("> ").strip()
            
            if prompt.lower() in ['quit', 'exit', 'q']:
                break
            
            if not prompt:
                print("Please enter a valid prompt.")
                continue
            
            print(f"\n🎨 Available styles: {', '.join(styles)}")
            style = input("Enter style (default: realistic): ").strip()
            if not style or style not in styles:
                style = "realistic"
            
            print(f"\n🔄 Generating image...")
            print(f"   Prompt: {prompt}")
            print(f"   Style: {style}")
            
            try:
                # Create temporary file
                with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp_file:
                    output_path = tmp_file.name
                
                # Generate image
                if style != "realistic":
                    result_path = generator.generate_image_with_style(
                        prompt, style, output_path, 512, 512, 30, 7.5
                    )
                else:
                    result_path = generator.generate_image(
                        prompt, output_path, 512, 512, 30, 7.5
                    )
                
                # Analyze the generated image
                analysis = generator.analyze_image(result_path)
                
                print(f"   ✅ Generated successfully!")
                print(f"   📊 Size: {analysis['width']}x{analysis['height']}")
                print(f"   📊 Brightness: {analysis['brightness']:.2f}")
                print(f"   📁 Saved to: {result_path}")
                
                # Ask if user wants to continue
                continue_demo = input(f"\nGenerate another image? (y/n): ").strip().lower()
                if continue_demo not in ['y', 'yes']:
                    break
                
            except Exception as e:
                print(f"   ❌ Error generating image: {e}")
                continue
        
        print(f"\n👋 Demo completed!")
        
    except Exception as e:
        print(f"❌ Interactive demo failed: {e}")

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Text-to-Image Demo")
    parser.add_argument("--interactive", "-i", action="store_true", 
                       help="Run interactive demo")
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_demo()
    else:
        success = run_demo()
        exit(0 if success else 1)

if __name__ == "__main__":
    main()
