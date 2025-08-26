#!/usr/bin/env python3
"""
Batch Processor for Text-to-Video Generation
Processes multiple text inputs to generate videos in bulk
"""

import os
import json
import csv
import argparse
import logging
from datetime import datetime
from pathlib import Path
from tqdm import tqdm
from text_to_video import TextToVideoGenerator

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BatchVideoProcessor:
    def __init__(self, model_name="damo-vilab/text-to-video-ms-1.7b", output_dir="batch_output"):
        """
        Initialize the batch processor
        
        Args:
            model_name (str): Name of the model to use
            output_dir (str): Directory to save generated videos
        """
        self.model_name = model_name
        self.output_dir = output_dir
        self.generator = None
        
        # Create output directory
        os.makedirs(output_dir, exist_ok=True)
        
        # Initialize generator
        self._initialize_generator()
    
    def _initialize_generator(self):
        """Initialize the video generator"""
        try:
            logger.info(f"Initializing generator with model: {self.model_name}")
            self.generator = TextToVideoGenerator(model_name=self.model_name)
            logger.info("Generator initialized successfully")
        except Exception as e:
            logger.error(f"Error initializing generator: {e}")
            raise
    
    def process_text_file(self, input_file, style="realistic", num_frames=16, fps=8,
                         width=256, height=256, steps=50, guidance=7.5):
        """
        Process a text file with one prompt per line
        
        Args:
            input_file (str): Path to the text file
            style (str): Style for video generation
            num_frames (int): Number of frames
            fps (int): Frames per second
            width (int): Video width
            height (int): Video height
            steps (int): Inference steps
            guidance (float): Guidance scale
        """
        try:
            logger.info(f"Processing text file: {input_file}")
            
            # Read prompts from file
            with open(input_file, 'r', encoding='utf-8') as f:
                prompts = [line.strip() for line in f if line.strip()]
            
            logger.info(f"Found {len(prompts)} prompts to process")
            
            # Process each prompt
            results = []
            for i, prompt in enumerate(tqdm(prompts, desc="Generating videos")):
                try:
                    # Generate filename
                    safe_prompt = "".join(c for c in prompt if c.isalnum() or c in (' ', '-', '_')).rstrip()
                    safe_prompt = safe_prompt[:50]  # Limit length
                    filename = f"video_{i+1:03d}_{safe_prompt}.mp4"
                    output_path = os.path.join(self.output_dir, filename)
                    
                    # Generate video
                    if style != "realistic":
                        output_path = self.generator.generate_video_with_style(
                            prompt=prompt,
                            style=style,
                            output_path=output_path,
                            num_frames=num_frames,
                            fps=fps,
                            width=width,
                            height=height,
                            num_inference_steps=steps,
                            guidance_scale=guidance
                        )
                    else:
                        output_path = self.generator.generate_video(
                            prompt=prompt,
                            output_path=output_path,
                            num_frames=num_frames,
                            fps=fps,
                            width=width,
                            height=height,
                            num_inference_steps=steps,
                            guidance_scale=guidance
                        )
                    
                    # Analyze video
                    analysis = self.generator.analyze_video(output_path)
                    
                    results.append({
                        "prompt": prompt,
                        "output_path": output_path,
                        "style": style,
                        "duration": analysis["duration"],
                        "fps": analysis["fps"],
                        "resolution": f"{analysis['width']}x{analysis['height']}",
                        "status": "success"
                    })
                    
                    logger.info(f"Generated video {i+1}/{len(prompts)}: {filename}")
                    
                except Exception as e:
                    logger.error(f"Error processing prompt {i+1}: {e}")
                    results.append({
                        "prompt": prompt,
                        "output_path": None,
                        "style": style,
                        "duration": None,
                        "fps": None,
                        "resolution": None,
                        "status": f"error: {str(e)}"
                    })
            
            # Save results
            self._save_results(results, "text_file_results")
            
            return results
            
        except Exception as e:
            logger.error(f"Error processing text file: {e}")
            raise
    
    def process_csv_file(self, input_file, prompt_column="prompt", style_column="style",
                        num_frames=16, fps=8, width=256, height=256, steps=50, guidance=7.5):
        """
        Process a CSV file with prompts and optional parameters
        
        Args:
            input_file (str): Path to the CSV file
            prompt_column (str): Name of the column containing prompts
            style_column (str): Name of the column containing styles (optional)
            num_frames (int): Default number of frames
            fps (int): Default frames per second
            width (int): Default video width
            height (int): Default video height
            steps (int): Default inference steps
            guidance (float): Default guidance scale
        """
        try:
            logger.info(f"Processing CSV file: {input_file}")
            
            # Read CSV file
            with open(input_file, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
            
            logger.info(f"Found {len(rows)} rows to process")
            
            # Process each row
            results = []
            for i, row in enumerate(tqdm(rows, desc="Generating videos")):
                try:
                    prompt = row[prompt_column]
                    style = row.get(style_column, "realistic")
                    
                    # Get parameters from row or use defaults
                    frames = int(row.get("frames", num_frames))
                    video_fps = int(row.get("fps", fps))
                    video_width = int(row.get("width", width))
                    video_height = int(row.get("height", height))
                    video_steps = int(row.get("steps", steps))
                    video_guidance = float(row.get("guidance", guidance))
                    
                    # Generate filename
                    safe_prompt = "".join(c for c in prompt if c.isalnum() or c in (' ', '-', '_')).rstrip()
                    safe_prompt = safe_prompt[:50]  # Limit length
                    filename = f"video_{i+1:03d}_{safe_prompt}.mp4"
                    output_path = os.path.join(self.output_dir, filename)
                    
                    # Generate video
                    if style != "realistic":
                        output_path = self.generator.generate_video_with_style(
                            prompt=prompt,
                            style=style,
                            output_path=output_path,
                            num_frames=frames,
                            fps=video_fps,
                            width=video_width,
                            height=video_height,
                            num_inference_steps=video_steps,
                            guidance_scale=video_guidance
                        )
                    else:
                        output_path = self.generator.generate_video(
                            prompt=prompt,
                            output_path=output_path,
                            num_frames=frames,
                            fps=video_fps,
                            width=video_width,
                            height=video_height,
                            num_inference_steps=video_steps,
                            guidance_scale=video_guidance
                        )
                    
                    # Analyze video
                    analysis = self.generator.analyze_video(output_path)
                    
                    results.append({
                        "prompt": prompt,
                        "output_path": output_path,
                        "style": style,
                        "frames": frames,
                        "fps": video_fps,
                        "width": video_width,
                        "height": video_height,
                        "steps": video_steps,
                        "guidance": video_guidance,
                        "duration": analysis["duration"],
                        "video_fps": analysis["fps"],
                        "resolution": f"{analysis['width']}x{analysis['height']}",
                        "status": "success"
                    })
                    
                    logger.info(f"Generated video {i+1}/{len(rows)}: {filename}")
                    
                except Exception as e:
                    logger.error(f"Error processing row {i+1}: {e}")
                    results.append({
                        "prompt": prompt if 'prompt' in locals() else "unknown",
                        "output_path": None,
                        "style": style if 'style' in locals() else "realistic",
                        "frames": frames if 'frames' in locals() else num_frames,
                        "fps": video_fps if 'video_fps' in locals() else fps,
                        "width": video_width if 'video_width' in locals() else width,
                        "height": video_height if 'video_height' in locals() else height,
                        "steps": video_steps if 'video_steps' in locals() else steps,
                        "guidance": video_guidance if 'video_guidance' in locals() else guidance,
                        "duration": None,
                        "video_fps": None,
                        "resolution": None,
                        "status": f"error: {str(e)}"
                    })
            
            # Save results
            self._save_results(results, "csv_file_results")
            
            return results
            
        except Exception as e:
            logger.error(f"Error processing CSV file: {e}")
            raise
    
    def process_json_file(self, input_file, num_frames=16, fps=8, width=256, height=256,
                         steps=50, guidance=7.5):
        """
        Process a JSON file with prompts and parameters
        
        Args:
            input_file (str): Path to the JSON file
            num_frames (int): Default number of frames
            fps (int): Default frames per second
            width (int): Default video width
            height (int): Default video height
            steps (int): Default inference steps
            guidance (float): Default guidance scale
        """
        try:
            logger.info(f"Processing JSON file: {input_file}")
            
            # Read JSON file
            with open(input_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Handle different JSON formats
            if isinstance(data, list):
                prompts = data
            elif isinstance(data, dict) and "prompts" in data:
                prompts = data["prompts"]
            else:
                raise ValueError("JSON file must contain a list of prompts or a dict with 'prompts' key")
            
            logger.info(f"Found {len(prompts)} prompts to process")
            
            # Process each prompt
            results = []
            for i, prompt_data in enumerate(tqdm(prompts, desc="Generating videos")):
                try:
                    # Handle different prompt formats
                    if isinstance(prompt_data, str):
                        prompt = prompt_data
                        style = "realistic"
                        frames = num_frames
                        video_fps = fps
                        video_width = width
                        video_height = height
                        video_steps = steps
                        video_guidance = guidance
                    elif isinstance(prompt_data, dict):
                        prompt = prompt_data.get("prompt", "")
                        style = prompt_data.get("style", "realistic")
                        frames = prompt_data.get("frames", num_frames)
                        video_fps = prompt_data.get("fps", fps)
                        video_width = prompt_data.get("width", width)
                        video_height = prompt_data.get("height", height)
                        video_steps = prompt_data.get("steps", steps)
                        video_guidance = prompt_data.get("guidance", guidance)
                    else:
                        raise ValueError(f"Invalid prompt format at index {i}")
                    
                    # Generate filename
                    safe_prompt = "".join(c for c in prompt if c.isalnum() or c in (' ', '-', '_')).rstrip()
                    safe_prompt = safe_prompt[:50]  # Limit length
                    filename = f"video_{i+1:03d}_{safe_prompt}.mp4"
                    output_path = os.path.join(self.output_dir, filename)
                    
                    # Generate video
                    if style != "realistic":
                        output_path = self.generator.generate_video_with_style(
                            prompt=prompt,
                            style=style,
                            output_path=output_path,
                            num_frames=frames,
                            fps=video_fps,
                            width=video_width,
                            height=video_height,
                            num_inference_steps=video_steps,
                            guidance_scale=video_guidance
                        )
                    else:
                        output_path = self.generator.generate_video(
                            prompt=prompt,
                            output_path=output_path,
                            num_frames=frames,
                            fps=video_fps,
                            width=video_width,
                            height=video_height,
                            num_inference_steps=video_steps,
                            guidance_scale=video_guidance
                        )
                    
                    # Analyze video
                    analysis = self.generator.analyze_video(output_path)
                    
                    results.append({
                        "prompt": prompt,
                        "output_path": output_path,
                        "style": style,
                        "frames": frames,
                        "fps": video_fps,
                        "width": video_width,
                        "height": video_height,
                        "steps": video_steps,
                        "guidance": video_guidance,
                        "duration": analysis["duration"],
                        "video_fps": analysis["fps"],
                        "resolution": f"{analysis['width']}x{analysis['height']}",
                        "status": "success"
                    })
                    
                    logger.info(f"Generated video {i+1}/{len(prompts)}: {filename}")
                    
                except Exception as e:
                    logger.error(f"Error processing prompt {i+1}: {e}")
                    results.append({
                        "prompt": prompt if 'prompt' in locals() else "unknown",
                        "output_path": None,
                        "style": style if 'style' in locals() else "realistic",
                        "frames": frames if 'frames' in locals() else num_frames,
                        "fps": video_fps if 'video_fps' in locals() else fps,
                        "width": video_width if 'video_width' in locals() else width,
                        "height": video_height if 'video_height' in locals() else height,
                        "steps": video_steps if 'video_steps' in locals() else steps,
                        "guidance": video_guidance if 'video_guidance' in locals() else guidance,
                        "duration": None,
                        "video_fps": None,
                        "resolution": None,
                        "status": f"error: {str(e)}"
                    })
            
            # Save results
            self._save_results(results, "json_file_results")
            
            return results
            
        except Exception as e:
            logger.error(f"Error processing JSON file: {e}")
            raise
    
    def _save_results(self, results, prefix):
        """Save processing results to files"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            
            # Save as JSON
            json_file = os.path.join(self.output_dir, f"{prefix}_{timestamp}.json")
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            
            # Save as CSV
            csv_file = os.path.join(self.output_dir, f"{prefix}_{timestamp}.csv")
            if results:
                with open(csv_file, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.DictWriter(f, fieldnames=results[0].keys())
                    writer.writeheader()
                    writer.writerows(results)
            
            # Create summary
            summary_file = os.path.join(self.output_dir, f"{prefix}_{timestamp}_summary.txt")
            successful = sum(1 for r in results if r["status"] == "success")
            failed = len(results) - successful
            
            with open(summary_file, 'w', encoding='utf-8') as f:
                f.write(f"Batch Processing Summary\n")
                f.write(f"=======================\n")
                f.write(f"Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"Total prompts: {len(results)}\n")
                f.write(f"Successful: {successful}\n")
                f.write(f"Failed: {failed}\n")
                f.write(f"Success rate: {successful/len(results)*100:.1f}%\n\n")
                
                if failed > 0:
                    f.write("Failed prompts:\n")
                    for result in results:
                        if result["status"] != "success":
                            f.write(f"- {result['prompt']}: {result['status']}\n")
            
            logger.info(f"Results saved to {self.output_dir}")
            logger.info(f"Summary: {successful} successful, {failed} failed")
            
        except Exception as e:
            logger.error(f"Error saving results: {e}")

def main():
    parser = argparse.ArgumentParser(description="Batch Text-to-Video Generation")
    parser.add_argument("input_file", help="Input file (.txt, .csv, or .json)")
    parser.add_argument("--model", default="damo-vilab/text-to-video-ms-1.7b", help="Model to use")
    parser.add_argument("--output-dir", default="batch_output", help="Output directory")
    parser.add_argument("--style", default="realistic", help="Default style")
    parser.add_argument("--frames", type=int, default=16, help="Number of frames")
    parser.add_argument("--fps", type=int, default=8, help="Frames per second")
    parser.add_argument("--width", type=int, default=256, help="Video width")
    parser.add_argument("--height", type=int, default=256, help="Video height")
    parser.add_argument("--steps", type=int, default=50, help="Inference steps")
    parser.add_argument("--guidance", type=float, default=7.5, help="Guidance scale")
    parser.add_argument("--prompt-column", default="prompt", help="CSV prompt column name")
    parser.add_argument("--style-column", default="style", help="CSV style column name")
    
    args = parser.parse_args()
    
    try:
        # Initialize processor
        processor = BatchVideoProcessor(args.model, args.output_dir)
        
        # Determine file type and process
        file_ext = Path(args.input_file).suffix.lower()
        
        if file_ext == ".txt":
            processor.process_text_file(
                args.input_file, args.style, args.frames, args.fps,
                args.width, args.height, args.steps, args.guidance
            )
        elif file_ext == ".csv":
            processor.process_csv_file(
                args.input_file, args.prompt_column, args.style_column,
                args.frames, args.fps, args.width, args.height, args.steps, args.guidance
            )
        elif file_ext == ".json":
            processor.process_json_file(
                args.input_file, args.frames, args.fps,
                args.width, args.height, args.steps, args.guidance
            )
        else:
            raise ValueError(f"Unsupported file type: {file_ext}")
        
        print(f"✅ Batch processing completed! Check {args.output_dir} for results.")
        
    except Exception as e:
        logger.error(f"Error in batch processing: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
