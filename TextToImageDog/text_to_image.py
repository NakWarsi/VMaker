#!/usr/bin/env python3
"""
Text-to-Image Generation Script
Uses open-source AI models to convert text input to image output
"""

import os
import torch
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from diffusers import StableDiffusionPipeline, DiffusionPipeline
from transformers import CLIPTextModel, CLIPTokenizer
import cv2
from skimage import io, transform
import logging
from datetime import datetime
import argparse
from tqdm import tqdm
import warnings

# Try to import xformers for memory efficiency, but don't fail if not available
try:
    import xformers
    XFORMERS_AVAILABLE = True
except ImportError:
    XFORMERS_AVAILABLE = False
    warnings.warn("xformers not available. Using standard attention mechanism.")

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TextToImageGenerator:
    def __init__(self, model_name="runwayml/stable-diffusion-v1-5", device=None):
        """
        Initialize the Text-to-Image generator
        
        Args:
            model_name (str): Name of the diffusion model to use
            device (str): Device to run the model on ('cuda', 'cpu', or None for auto)
        """
        self.model_name = model_name
        self.device = device if device else ("cuda" if torch.cuda.is_available() else "cpu")
        
        logger.info(f"Initializing Text-to-Image generator with model: {model_name}")
        logger.info(f"Using device: {self.device}")
        
        self._load_models()
    
    def _load_models(self):
        """Load the necessary models"""
        try:
            # Load Stable Diffusion pipeline
            logger.info("Loading Stable Diffusion model...")
            self.pipeline = StableDiffusionPipeline.from_pretrained(
                self.model_name,
                torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
                safety_checker=None,
                requires_safety_checker=False
            )
            
            # Move to device
            self.pipeline = self.pipeline.to(self.device)
            
            # Enable memory efficient attention if available
            if XFORMERS_AVAILABLE and hasattr(self.pipeline, "enable_xformers_memory_efficient_attention"):
                try:
                    self.pipeline.enable_xformers_memory_efficient_attention()
                    logger.info("Enabled xformers memory efficient attention")
                except Exception as e:
                    logger.warning(f"Failed to enable xformers: {e}. Using standard attention")
            else:
                logger.info("Using standard attention mechanism")
            
            logger.info("Stable Diffusion model loaded successfully")
                
        except Exception as e:
            logger.error(f"Error loading models: {e}")
            raise
    
    def generate_image(self, prompt, output_path="output_image.png", 
                      width=512, height=512, num_inference_steps=50, 
                      guidance_scale=7.5, seed=None):
        """
        Generate image from text prompt
        
        Args:
            prompt (str): Text prompt describing the image to generate
            output_path (str): Path to save the output image
            width (int): Width of the generated image
            height (int): Height of the generated image
            num_inference_steps (int): Number of denoising steps
            guidance_scale (float): Guidance scale for classifier-free guidance
            seed (int): Random seed for reproducibility
            
        Returns:
            str: Path to the generated image file
        """
        try:
            logger.info(f"Generating image for prompt: {prompt[:50]}...")
            
            # Set seed for reproducibility
            if seed is not None:
                torch.manual_seed(seed)
                torch.cuda.manual_seed(seed)
            
            # Generate image
            with torch.no_grad():
                image = self.pipeline(
                    prompt=prompt,
                    width=width,
                    height=height,
                    num_inference_steps=num_inference_steps,
                    guidance_scale=guidance_scale,
                    generator=torch.Generator(device=self.device).manual_seed(seed) if seed else None
                ).images[0]
            
            # Save image
            image.save(output_path)
            
            logger.info(f"Image generated successfully: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error generating image: {e}")
            raise
    
    def generate_image_with_style(self, prompt, style="realistic", output_path="output_styled.png",
                                 width=512, height=512, num_inference_steps=50, guidance_scale=7.5):
        """
        Generate image with specific style
        
        Args:
            prompt (str): Base text prompt
            style (str): Style to apply ('realistic', 'artistic', 'cartoon', 'anime', 'photographic')
            output_path (str): Path to save the output image
            width (int): Width of the generated image
            height (int): Height of the generated image
            num_inference_steps (int): Number of denoising steps
            guidance_scale (float): Guidance scale
            
        Returns:
            str: Path to the generated image file
        """
        try:
            logger.info(f"Generating styled image: {style}")
            
            # Style modifiers
            style_modifiers = {
                "realistic": "realistic, highly detailed, professional photography",
                "artistic": "artistic, oil painting, masterpiece, detailed",
                "cartoon": "cartoon style, animated, colorful, simple",
                "anime": "anime style, manga, Japanese animation, detailed",
                "photographic": "photographic, high resolution, sharp focus, detailed"
            }
            
            # Combine prompt with style
            styled_prompt = f"{prompt}, {style_modifiers.get(style.lower(), '')}"
            
            return self.generate_image(
                styled_prompt, output_path, width, height, 
                num_inference_steps, guidance_scale
            )
            
        except Exception as e:
            logger.error(f"Error generating styled image: {e}")
            raise
    
    def generate_image_variations(self, base_image_path, output_dir="variations", 
                                 num_variations=4, strength=0.8):
        """
        Generate variations of an existing image
        
        Args:
            base_image_path (str): Path to the base image
            output_dir (str): Directory to save variations
            num_variations (int): Number of variations to generate
            strength (float): Strength of variation (0.0 to 1.0)
            
        Returns:
            list: List of paths to generated variations
        """
        try:
            logger.info(f"Generating {num_variations} variations of {base_image_path}")
            
            # Create output directory
            os.makedirs(output_dir, exist_ok=True)
            
            # Load base image
            base_image = Image.open(base_image_path)
            
            # Generate variations
            variations = []
            for i in range(num_variations):
                output_path = os.path.join(output_dir, f"variation_{i+1}.png")
                
                # Generate variation
                with torch.no_grad():
                    variation = self.pipeline(
                        prompt="variation of the image",
                        image=base_image,
                        strength=strength,
                        guidance_scale=7.5
                    ).images[0]
                
                variation.save(output_path)
                variations.append(output_path)
                logger.info(f"Variation {i+1} saved: {output_path}")
            
            return variations
            
        except Exception as e:
            logger.error(f"Error generating variations: {e}")
            raise
    
    def analyze_image(self, image_path):
        """
        Analyze generated image
        
        Args:
            image_path (str): Path to the image to analyze
        """
        try:
            # Load image
            image = Image.open(image_path)
            
            # Get image properties
            width, height = image.size
            mode = image.mode
            
            # Convert to numpy for analysis
            img_array = np.array(image)
            
            # Calculate basic statistics
            mean_color = np.mean(img_array, axis=(0, 1))
            std_color = np.std(img_array, axis=(0, 1))
            brightness = np.mean(img_array)
            contrast = np.std(img_array)
            
            logger.info(f"Image Analysis for {image_path}:")
            logger.info(f"  Dimensions: {width}x{height}")
            logger.info(f"  Mode: {mode}")
            logger.info(f"  Mean color (RGB): {mean_color}")
            logger.info(f"  Color std: {std_color}")
            logger.info(f"  Brightness: {brightness:.2f}")
            logger.info(f"  Contrast: {contrast:.2f}")
            
            return {
                "width": width,
                "height": height,
                "mode": mode,
                "mean_color": mean_color.tolist(),
                "std_color": std_color.tolist(),
                "brightness": float(brightness),
                "contrast": float(contrast)
            }
            
        except Exception as e:
            logger.error(f"Error analyzing image: {e}")
            raise
    
    def create_image_grid(self, image_paths, output_path="image_grid.png", 
                         grid_size=(2, 2), image_size=(256, 256)):
        """
        Create a grid of images
        
        Args:
            image_paths (list): List of image paths
            output_path (str): Path to save the grid
            grid_size (tuple): Grid dimensions (rows, cols)
            image_size (tuple): Size of each image in grid
            
        Returns:
            str: Path to the generated grid image
        """
        try:
            logger.info(f"Creating image grid with {len(image_paths)} images")
            
            rows, cols = grid_size
            grid_width = cols * image_size[0]
            grid_height = rows * image_size[1]
            
            # Create grid image
            grid_image = Image.new('RGB', (grid_width, grid_height), 'white')
            
            for i, img_path in enumerate(image_paths[:rows*cols]):
                if os.path.exists(img_path):
                    # Load and resize image
                    img = Image.open(img_path)
                    img = img.resize(image_size, Image.Resampling.LANCZOS)
                    
                    # Calculate position
                    row = i // cols
                    col = i % cols
                    x = col * image_size[0]
                    y = row * image_size[1]
                    
                    # Paste image
                    grid_image.paste(img, (x, y))
            
            # Save grid
            grid_image.save(output_path)
            logger.info(f"Image grid saved: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error creating image grid: {e}")
            raise

def main():
    parser = argparse.ArgumentParser(description="Text-to-Image Generation")
    parser.add_argument("--prompt", type=str, required=True, help="Text prompt for image generation")
    parser.add_argument("--output", type=str, default="output.png", help="Output image file path")
    parser.add_argument("--model", type=str, default="runwayml/stable-diffusion-v1-5", help="Model to use")
    parser.add_argument("--style", type=str, default="realistic", 
                       choices=["realistic", "artistic", "cartoon", "anime", "photographic"], 
                       help="Style for image generation")
    parser.add_argument("--width", type=int, default=512, help="Image width")
    parser.add_argument("--height", type=int, default=512, help="Image height")
    parser.add_argument("--steps", type=int, default=50, help="Number of inference steps")
    parser.add_argument("--guidance", type=float, default=7.5, help="Guidance scale")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    parser.add_argument("--analyze", action="store_true", help="Analyze the generated image")
    
    args = parser.parse_args()
    
    try:
        # Initialize generator
        generator = TextToImageGenerator(model_name=args.model)
        
        # Generate image
        if args.style != "realistic":
            output_path = generator.generate_image_with_style(
                args.prompt, args.style, args.output, args.width, args.height,
                args.steps, args.guidance
            )
        else:
            output_path = generator.generate_image(
                args.prompt, args.output, args.width, args.height,
                args.steps, args.guidance, args.seed
            )
        
        # Analyze if requested
        if args.analyze and output_path:
            generator.analyze_image(output_path)
        
        print(f"Image generated successfully: {output_path}")
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
