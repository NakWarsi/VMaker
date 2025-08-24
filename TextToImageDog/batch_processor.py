#!/usr/bin/env python3
"""
Batch Processing Script for Text-to-Image Generation
Process multiple text inputs to generate multiple images
"""

import os
import json
import csv
from pathlib import Path
from text_to_image import TextToImageGenerator
import logging
from datetime import datetime
import argparse

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BatchImageProcessor:
    def __init__(self, model_name="runwayml/stable-diffusion-v1-5", output_dir="batch_output"):
        """
        Initialize the batch processor
        
        Args:
            model_name (str): Name of the model to use
            output_dir (str): Directory to save generated images
        """
        self.generator = TextToImageGenerator(model_name=model_name)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        logger.info(f"Batch processor initialized with model: {model_name}")
        logger.info(f"Output directory: {self.output_dir}")
    
    def process_text_file(self, input_file, style="realistic", width=512, height=512, 
                         steps=50, guidance=7.5, seed=None):
        """
        Process a text file with one prompt per line
        
        Args:
            input_file (str): Path to text file with prompts
            style (str): Style to apply to all images
            width (int): Image width
            height (int): Image height
            steps (int): Number of inference steps
            guidance (float): Guidance scale
            seed (int): Random seed
            
        Returns:
            list: List of generated image paths
        """
        try:
            logger.info(f"Processing text file: {input_file}")
            
            with open(input_file, 'r', encoding='utf-8') as f:
                prompts = [line.strip() for line in f if line.strip()]
            
            logger.info(f"Found {len(prompts)} prompts to process")
            
            results = []
            for i, prompt in enumerate(prompts):
                logger.info(f"Processing prompt {i+1}/{len(prompts)}: {prompt[:50]}...")
                
                # Generate filename
                safe_prompt = "".join(c for c in prompt if c.isalnum() or c in (' ', '-', '_')).rstrip()
                safe_prompt = safe_prompt[:50]  # Limit length
                filename = f"{i+1:03d}_{safe_prompt}.png"
                output_path = self.output_dir / filename
                
                try:
                    # Generate image
                    if style != "realistic":
                        result_path = self.generator.generate_image_with_style(
                            prompt, style, str(output_path), width, height, steps, guidance
                        )
                    else:
                        result_path = self.generator.generate_image(
                            prompt, str(output_path), width, height, steps, guidance, seed
                        )
                    
                    results.append({
                        'prompt': prompt,
                        'image_path': result_path,
                        'status': 'success'
                    })
                    
                    logger.info(f"✅ Generated: {filename}")
                    
                except Exception as e:
                    logger.error(f"❌ Failed to generate image for prompt {i+1}: {e}")
                    results.append({
                        'prompt': prompt,
                        'image_path': None,
                        'status': f'error: {str(e)}'
                    })
            
            return results
            
        except Exception as e:
            logger.error(f"Error processing text file: {e}")
            raise
    
    def process_csv_file(self, input_file, prompt_column="prompt", style="realistic", 
                        width=512, height=512, steps=50, guidance=7.5):
        """
        Process a CSV file with prompts and parameters
        
        Args:
            input_file (str): Path to CSV file
            prompt_column (str): Name of column containing prompts
            style (str): Default style (can be overridden by CSV)
            width (int): Default width
            height (int): Default height
            steps (int): Default steps
            guidance (float): Default guidance scale
            
        Returns:
            list: List of generated image paths
        """
        try:
            logger.info(f"Processing CSV file: {input_file}")
            
            results = []
            with open(input_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                
                for i, row in enumerate(reader):
                    prompt = row.get(prompt_column, '').strip()
                    if not prompt:
                        continue
                    
                    # Get parameters from CSV or use defaults
                    img_style = row.get('style', style)
                    img_width = int(row.get('width', width))
                    img_height = int(row.get('height', height))
                    img_steps = int(row.get('steps', steps))
                    img_guidance = float(row.get('guidance', guidance))
                    img_seed = int(row.get('seed', 0)) if row.get('seed') else None
                    
                    logger.info(f"Processing row {i+1}: {prompt[:50]}...")
                    
                    # Generate filename
                    safe_prompt = "".join(c for c in prompt if c.isalnum() or c in (' ', '-', '_')).rstrip()
                    safe_prompt = safe_prompt[:50]
                    filename = f"{i+1:03d}_{safe_prompt}.png"
                    output_path = self.output_dir / filename
                    
                    try:
                        # Generate image
                        if img_style != "realistic":
                            result_path = self.generator.generate_image_with_style(
                                prompt, img_style, str(output_path), img_width, img_height, 
                                img_steps, img_guidance
                            )
                        else:
                            result_path = self.generator.generate_image(
                                prompt, str(output_path), img_width, img_height, 
                                img_steps, img_guidance, img_seed
                            )
                        
                        results.append({
                            'prompt': prompt,
                            'image_path': result_path,
                            'style': img_style,
                            'width': img_width,
                            'height': img_height,
                            'steps': img_steps,
                            'guidance': img_guidance,
                            'seed': img_seed,
                            'status': 'success'
                        })
                        
                        logger.info(f"✅ Generated: {filename}")
                        
                    except Exception as e:
                        logger.error(f"❌ Failed to generate image for row {i+1}: {e}")
                        results.append({
                            'prompt': prompt,
                            'image_path': None,
                            'status': f'error: {str(e)}'
                        })
            
            return results
            
        except Exception as e:
            logger.error(f"Error processing CSV file: {e}")
            raise
    
    def process_json_file(self, input_file, style="realistic", width=512, height=512, 
                         steps=50, guidance=7.5):
        """
        Process a JSON file with prompts and parameters
        
        Args:
            input_file (str): Path to JSON file
            style (str): Default style
            width (int): Default width
            height (int): Default height
            steps (int): Default steps
            guidance (float): Default guidance scale
            
        Returns:
            list: List of generated image paths
        """
        try:
            logger.info(f"Processing JSON file: {input_file}")
            
            with open(input_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Handle different JSON formats
            if isinstance(data, list):
                prompts = data
            elif isinstance(data, dict) and 'prompts' in data:
                prompts = data['prompts']
            else:
                raise ValueError("JSON file should contain a list of prompts or a dict with 'prompts' key")
            
            logger.info(f"Found {len(prompts)} prompts to process")
            
            results = []
            for i, prompt_data in enumerate(prompts):
                if isinstance(prompt_data, str):
                    prompt = prompt_data
                    img_style = style
                    img_width = width
                    img_height = height
                    img_steps = steps
                    img_guidance = guidance
                    img_seed = None
                elif isinstance(prompt_data, dict):
                    prompt = prompt_data.get('prompt', '').strip()
                    img_style = prompt_data.get('style', style)
                    img_width = prompt_data.get('width', width)
                    img_height = prompt_data.get('height', height)
                    img_steps = prompt_data.get('steps', steps)
                    img_guidance = prompt_data.get('guidance', guidance)
                    img_seed = prompt_data.get('seed')
                else:
                    continue
                
                if not prompt:
                    continue
                
                logger.info(f"Processing prompt {i+1}/{len(prompts)}: {prompt[:50]}...")
                
                # Generate filename
                safe_prompt = "".join(c for c in prompt if c.isalnum() or c in (' ', '-', '_')).rstrip()
                safe_prompt = safe_prompt[:50]
                filename = f"{i+1:03d}_{safe_prompt}.png"
                output_path = self.output_dir / filename
                
                try:
                    # Generate image
                    if img_style != "realistic":
                        result_path = self.generator.generate_image_with_style(
                            prompt, img_style, str(output_path), img_width, img_height, 
                            img_steps, img_guidance
                        )
                    else:
                        result_path = self.generator.generate_image(
                            prompt, str(output_path), img_width, img_height, 
                            img_steps, img_guidance, img_seed
                        )
                    
                    results.append({
                        'prompt': prompt,
                        'image_path': result_path,
                        'style': img_style,
                        'width': img_width,
                        'height': img_height,
                        'steps': img_steps,
                        'guidance': img_guidance,
                        'seed': img_seed,
                        'status': 'success'
                    })
                    
                    logger.info(f"✅ Generated: {filename}")
                    
                except Exception as e:
                    logger.error(f"❌ Failed to generate image for prompt {i+1}: {e}")
                    results.append({
                        'prompt': prompt,
                        'image_path': None,
                        'status': f'error: {str(e)}'
                    })
            
            return results
            
        except Exception as e:
            logger.error(f"Error processing JSON file: {e}")
            raise
    
    def save_results(self, results, output_file="batch_results.json"):
        """Save processing results to a JSON file"""
        try:
            output_path = self.output_dir / output_file
            
            # Convert Path objects to strings for JSON serialization
            serializable_results = []
            for result in results:
                serializable_result = result.copy()
                if serializable_result.get('image_path'):
                    serializable_result['image_path'] = str(serializable_result['image_path'])
                serializable_results.append(serializable_result)
            
            with open(output_path, 'w', encoding='utf-8') as f:
                json.dump(serializable_results, f, indent=2, ensure_ascii=False)
            
            logger.info(f"Results saved to: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error saving results: {e}")
            raise

def main():
    parser = argparse.ArgumentParser(description="Batch Text-to-Image Processing")
    parser.add_argument("input_file", help="Input file (txt, csv, or json)")
    parser.add_argument("--output-dir", default="batch_output", help="Output directory")
    parser.add_argument("--model", default="runwayml/stable-diffusion-v1-5", help="Model to use")
    parser.add_argument("--style", default="realistic", 
                       choices=["realistic", "artistic", "cartoon", "anime", "photographic"],
                       help="Style for image generation")
    parser.add_argument("--width", type=int, default=512, help="Image width")
    parser.add_argument("--height", type=int, default=512, help="Image height")
    parser.add_argument("--steps", type=int, default=50, help="Number of inference steps")
    parser.add_argument("--guidance", type=float, default=7.5, help="Guidance scale")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    parser.add_argument("--prompt-column", default="prompt", help="CSV column name for prompts")
    
    args = parser.parse_args()
    
    try:
        # Initialize processor
        processor = BatchImageProcessor(args.model, args.output_dir)
        
        # Determine file type and process
        file_ext = Path(args.input_file).suffix.lower()
        
        if file_ext == '.txt':
            results = processor.process_text_file(
                args.input_file, args.style, args.width, args.height,
                args.steps, args.guidance, args.seed
            )
        elif file_ext == '.csv':
            results = processor.process_csv_file(
                args.input_file, args.prompt_column, args.style,
                args.width, args.height, args.steps, args.guidance
            )
        elif file_ext == '.json':
            results = processor.process_json_file(
                args.input_file, args.style, args.width, args.height,
                args.steps, args.guidance
            )
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
        
        # Save results
        processor.save_results(results)
        
        # Print summary
        successful = sum(1 for r in results if r['status'] == 'success')
        total = len(results)
        
        print(f"\n📊 Batch Processing Summary:")
        print(f"Total prompts: {total}")
        print(f"Successful: {successful}")
        print(f"Failed: {total - successful}")
        print(f"Success rate: {(successful/total)*100:.1f}%")
        print(f"Output directory: {args.output_dir}")
        
    except Exception as e:
        logger.error(f"Error in batch processing: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
