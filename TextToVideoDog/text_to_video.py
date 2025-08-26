#!/usr/bin/env python3
"""
Text-to-Video Generation Script
Uses open-source AI models to convert text input to video output
"""

import os
import torch
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt
from diffusers import DiffusionPipeline, TextToVideoSDPipeline, VideoToVideoSDPipeline
from transformers import CLIPTextModel, CLIPTokenizer
import cv2
from skimage import io, transform
import logging
from datetime import datetime
import argparse
from tqdm import tqdm
import warnings
import imageio
import moviepy as mp
from moviepy import VideoFileClip, AudioFileClip, CompositeVideoClip
import av
import tempfile

# Try to import xformers for memory efficiency, but don't fail if not available
try:
    import xformers
    XFORMERS_AVAILABLE = True
except ImportError:
    XFORMERS_AVAILABLE = False
    warnings.warn("xformers not available. Using standard attention mechanism.")

# GLOBAL FIX: Suppress numpy array comparison warnings and handle them safely
import numpy as np
import warnings

# Suppress the specific warning about ambiguous truth values
warnings.filterwarnings('ignore', message='.*truth value of an array with more than one element is ambiguous.*')
warnings.filterwarnings('ignore', message='.*elementwise comparison failed.*')

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class TextToVideoGenerator:
    def __init__(self, model_name="damo-vilab/text-to-video-ms-1.7b", device=None):
        """
        Initialize the Text-to-Video generator
        
        Args:
            model_name (str): Name of the diffusion model to use
            device (str): Device to run the model on ('cuda', 'cpu', or None for auto)
        """
        self.model_name = model_name
        
        # Force GPU usage if available, otherwise use CPU
        if device:
            self.device = device
        elif torch.cuda.is_available():
            self.device = "cuda"
            logger.info(f"CUDA available: {torch.cuda.get_device_name()}")
            logger.info(f"CUDA memory: {torch.cuda.get_device_properties(0).total_memory / 1024**3:.1f} GB")
        else:
            self.device = "cpu"
            logger.warning("CUDA not available, using CPU (this will be much slower)")
        
        logger.info(f"Initializing Text-to-Video generator with model: {model_name}")
        logger.info(f"Using device: {self.device}")
        
        self._load_models()
    
    def _load_models(self):
        """Load the necessary models"""
        try:
            # Load Text-to-Video pipeline
            logger.info("Loading Text-to-Video model...")
            
            # Set up model loading parameters for GPU optimization
            model_kwargs = {}
            if self.device == "cuda":
                model_kwargs.update({
                    "torch_dtype": torch.float16,
                    "variant": "fp16",
                    "low_cpu_mem_usage": True
                })
                # Clear GPU cache before loading
                torch.cuda.empty_cache()
            
            self.pipeline = DiffusionPipeline.from_pretrained(
                self.model_name,
                **model_kwargs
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
            
            # Enable model optimization for GPU
            if self.device == "cuda":
                try:
                    self.pipeline.enable_model_cpu_offload()
                    logger.info("Enabled model CPU offload for memory efficiency")
                except:
                    pass
                
                try:
                    self.pipeline.enable_attention_slicing()
                    logger.info("Enabled attention slicing for memory efficiency")
                except:
                    pass
            
            logger.info("Text-to-Video model loaded successfully")
                
        except Exception as e:
            logger.error(f"Error loading models: {e}")
            raise
    
    def generate_video(self, prompt, output_path="output_video.mp4", 
                      num_frames=16, fps=8, width=256, height=256, 
                      num_inference_steps=50, guidance_scale=7.5, seed=None):
        """
        Generate video from text prompt
        
        Args:
            prompt (str): Text prompt describing the video to generate
            output_path (str): Path to save the output video
            num_frames (int): Number of frames to generate
            fps (int): Frames per second for the output video
            width (int): Width of the generated video
            height (int): Height of the generated video
            num_inference_steps (int): Number of denoising steps
            guidance_scale (float): Guidance scale for classifier-free guidance
            seed (int): Random seed for reproducibility
            
        Returns:
            str: Path to the generated video file
        """
        try:
            logger.info(f"Generating video for prompt: {prompt[:50]}...")
            
            # Set seed for reproducibility
            if seed is not None:
                torch.manual_seed(seed)
                torch.cuda.manual_seed(seed)
            
            # Suppress numpy warnings during generation
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
            
            # Generate video frames
            with torch.no_grad():
                result = self.pipeline(
                    prompt=prompt,
                    num_inference_steps=num_inference_steps,
                    guidance_scale=guidance_scale,
                    num_frames=num_frames,
                    width=width,
                    height=height,
                    generator=torch.Generator(device=self.device).manual_seed(seed) if seed else None
                )
                
                # Extract frames from the result
                if hasattr(result, 'frames') and result.frames:
                    video_frames = result.frames[0]
                elif hasattr(result, 'images'):
                    video_frames = result.images
                else:
                    video_frames = result
            
            # Convert to numpy array and ensure proper format
            if isinstance(video_frames, torch.Tensor):
                video_frames = video_frames.cpu().numpy()
            else:
                video_frames = np.array(video_frames)
            
            # Ensure frames are in the correct range (0-255)
            # COMPLETELY ELIMINATE any numpy array comparisons to avoid ambiguous truth value errors
            try:
                # Always clip and convert to uint8 without any conditional checks
                # This prevents any numpy array comparison issues
                video_frames = np.clip(video_frames, 0, 1)
                video_frames = (video_frames * 255).astype(np.uint8)
            except Exception as e:
                logger.warning(f"Error in primary conversion: {e}, trying alternative method")
                try:
                    # Alternative: try clipping to 0-255 range directly
                    video_frames = np.clip(video_frames, 0, 255).astype(np.uint8)
                except Exception as e2:
                    logger.warning(f"Error in alternative conversion: {e2}, using direct conversion")
                    # Last resort: direct conversion
                    video_frames = video_frames.astype(np.uint8)
            
            # Save video
            self._save_video_frames(video_frames, output_path, fps)
            
            logger.info(f"Video generated successfully: {output_path}")
            return output_path
            
        except Exception as e:
            # Handle numpy array comparison errors specifically
            if "ambiguous" in str(e) and "truth value" in str(e):
                logger.error(f"Numpy array comparison error detected: {e}")
                logger.info("Attempting to fix with alternative conversion method...")
                try:
                    # Alternative approach: force conversion without any comparisons
                    if isinstance(video_frames, torch.Tensor):
                        video_frames = video_frames.cpu().numpy()
                    else:
                        video_frames = np.array(video_frames)
                    
                    # Force conversion to uint8 without any checks
                    video_frames = np.clip(video_frames, 0, 255).astype(np.uint8)
                    self._save_video_frames(video_frames, output_path, fps)
                    logger.info(f"Video generated successfully with alternative method: {output_path}")
                    return output_path
                except Exception as e2:
                    logger.error(f"Alternative method also failed: {e2}")
                    raise e
            else:
                logger.error(f"Error generating video: {e}")
                raise
    
    def generate_video_with_style(self, prompt, style="realistic", output_path="output_styled_video.mp4",
                                 num_frames=16, fps=8, width=256, height=256, 
                                 num_inference_steps=50, guidance_scale=7.5):
        """
        Generate video with specific style
        
        Args:
            prompt (str): Base text prompt
            style (str): Style to apply ('realistic', 'artistic', 'cartoon', 'anime', 'cinematic')
            output_path (str): Path to save the output video
            num_frames (int): Number of frames to generate
            fps (int): Frames per second
            width (int): Width of the generated video
            height (int): Height of the generated video
            num_inference_steps (int): Number of denoising steps
            guidance_scale (float): Guidance scale
            
        Returns:
            str: Path to the generated video file
        """
        try:
            logger.info(f"Generating styled video: {style}")
            
            # Style modifiers
            style_modifiers = {
                "realistic": "realistic, highly detailed, professional cinematography",
                "artistic": "artistic, oil painting style, masterpiece, detailed",
                "cartoon": "cartoon style, animated, colorful, simple",
                "anime": "anime style, manga, Japanese animation, detailed",
                "cinematic": "cinematic, movie quality, professional lighting, detailed"
            }
            
            # Combine prompt with style
            styled_prompt = f"{prompt}, {style_modifiers.get(style.lower(), '')}"
            
            return self.generate_video(
                styled_prompt, output_path, num_frames, fps, width, height,
                num_inference_steps, guidance_scale
            )
            
        except Exception as e:
            logger.error(f"Error generating styled video: {e}")
            raise
    
    def generate_video_variations(self, base_video_path, output_dir="variations", 
                                 num_variations=4, strength=0.8):
        """
        Generate variations of an existing video
        
        Args:
            base_video_path (str): Path to the base video
            output_dir (str): Directory to save variations
            num_variations (int): Number of variations to generate
            strength (float): Strength of variation (0.0 to 1.0)
            
        Returns:
            list: List of paths to generated variations
        """
        try:
            logger.info(f"Generating {num_variations} variations of {base_video_path}")
            
            # Create output directory
            os.makedirs(output_dir, exist_ok=True)
            
            # Load base video frames
            base_frames = self._load_video_frames(base_video_path)
            
            # Generate variations
            variations = []
            for i in range(num_variations):
                output_path = os.path.join(output_dir, f"variation_{i+1}.mp4")
                
                # Generate variation using video-to-video pipeline
                with torch.no_grad():
                    variation_frames = self.pipeline(
                        prompt="variation of the video",
                        video=base_frames,
                        strength=strength,
                        guidance_scale=7.5
                    ).frames[0]
                
                # Save variation
                self._save_video_frames(variation_frames, output_path, fps=8)
                variations.append(output_path)
                logger.info(f"Variation {i+1} saved: {output_path}")
            
            return variations
            
        except Exception as e:
            logger.error(f"Error generating variations: {e}")
            raise
    
    def _save_video_frames(self, frames, output_path, fps=8):
        """
        Save video frames to file
        
        Args:
            frames: List of PIL images or numpy array
            output_path (str): Path to save the video
            fps (int): Frames per second
        """
        try:
            # Convert frames to proper format
            if isinstance(frames, np.ndarray):
                # Handle different array shapes and data types
                # COMPLETELY ELIMINATE any numpy array comparisons to avoid ambiguous truth value errors
                try:
                    # Always clip and convert to uint8 without any conditional checks
                    # This prevents any numpy array comparison issues
                    frames = np.clip(frames, 0, 1)
                    frames = (frames * 255).astype(np.uint8)
                except Exception as e:
                    logger.warning(f"Error in primary conversion: {e}, trying alternative method")
                    try:
                        # Alternative: try clipping to 0-255 range directly
                        frames = np.clip(frames, 0, 255).astype(np.uint8)
                    except Exception as e2:
                        logger.warning(f"Error in alternative conversion: {e2}, using direct conversion")
                        # Last resort: direct conversion
                        frames = frames.astype(np.uint8)
                
                # Ensure proper shape (frames, height, width, channels)
                if len(frames.shape) == 4:
                    # Already in correct format
                    pil_frames = [Image.fromarray(frame) for frame in frames]
                elif len(frames.shape) == 3:
                    # Single frame or wrong format
                    if frames.shape[0] == 3:  # (channels, height, width)
                        frames = np.transpose(frames, (1, 2, 0))
                        pil_frames = [Image.fromarray(frames)]
                    else:  # (height, width, channels)
                        pil_frames = [Image.fromarray(frames)]
                else:
                    logger.error(f"Unexpected frame shape: {frames.shape}")
                    raise ValueError(f"Cannot handle frame shape: {frames.shape}")
            else:
                pil_frames = frames
            
            # Save using imageio
            imageio.mimsave(output_path, pil_frames, fps=fps)
            
        except Exception as e:
            logger.error(f"Error saving video: {e}")
            raise
    
    def _load_video_frames(self, video_path):
        """
        Load video frames from file
        
        Args:
            video_path (str): Path to the video file
            
        Returns:
            list: List of PIL images
        """
        try:
            # Load video using moviepy
            video = VideoFileClip(video_path)
            frames = []
            
            for frame in video.iter_frames():
                pil_frame = Image.fromarray(frame)
                frames.append(pil_frame)
            
            video.close()
            return frames
            
        except Exception as e:
            logger.error(f"Error loading video frames: {e}")
            raise
    
    def analyze_video(self, video_path):
        """
        Analyze generated video
        
        Args:
            video_path (str): Path to the video to analyze
        """
        try:
            # Load video
            video = VideoFileClip(video_path)
            
            # Get video properties
            duration = video.duration
            fps = video.fps
            size = video.size
            n_frames = int(duration * fps)
            
            # Get first frame for analysis
            first_frame = video.get_frame(0)
            img_array = np.array(first_frame)
            
            # Calculate basic statistics
            mean_color = np.mean(img_array, axis=(0, 1))
            std_color = np.std(img_array, axis=(0, 1))
            brightness = np.mean(img_array)
            contrast = np.std(img_array)
            
            video.close()
            
            logger.info(f"Video Analysis for {video_path}:")
            logger.info(f"  Duration: {duration:.2f} seconds")
            logger.info(f"  FPS: {fps}")
            logger.info(f"  Size: {size[0]}x{size[1]}")
            logger.info(f"  Number of frames: {n_frames}")
            logger.info(f"  Mean color (RGB): {mean_color}")
            logger.info(f"  Color std: {std_color}")
            logger.info(f"  Brightness: {brightness:.2f}")
            logger.info(f"  Contrast: {contrast:.2f}")
            
            return {
                "duration": duration,
                "fps": fps,
                "width": size[0],
                "height": size[1],
                "num_frames": n_frames,
                "mean_color": mean_color.tolist(),
                "std_color": std_color.tolist(),
                "brightness": float(brightness),
                "contrast": float(contrast)
            }
            
        except Exception as e:
            logger.error(f"Error analyzing video: {e}")
            raise
    
    def create_video_grid(self, video_paths, output_path="video_grid.mp4", 
                         grid_size=(2, 2), fps=8):
        """
        Create a grid of videos
        
        Args:
            video_paths (list): List of video paths
            output_path (str): Path to save the grid
            grid_size (tuple): Grid dimensions (rows, cols)
            fps (int): Frames per second for output
            
        Returns:
            str: Path to the generated grid video
        """
        try:
            logger.info(f"Creating video grid with {len(video_paths)} videos")
            
            rows, cols = grid_size
            max_videos = rows * cols
            
            # Load videos
            videos = []
            for i, video_path in enumerate(video_paths[:max_videos]):
                if os.path.exists(video_path):
                    video = VideoFileClip(video_path)
                    videos.append(video)
                else:
                    # Create blank video if file doesn't exist
                    blank_video = VideoFileClip(video_paths[0]).set_duration(1)
                    videos.append(blank_video)
            
            # Create grid function
            def make_frame(t):
                # Create grid frame
                grid_width = cols * 256
                grid_height = rows * 256
                grid_frame = np.zeros((grid_height, grid_width, 3), dtype=np.uint8)
                
                for i, video in enumerate(videos):
                    if i >= max_videos:
                        break
                    
                    try:
                        frame = video.get_frame(t)
                        frame = cv2.resize(frame, (256, 256))
                        
                        row = i // cols
                        col = i % cols
                        x = col * 256
                        y = row * 256
                        
                        grid_frame[y:y+256, x:x+256] = frame
                    except:
                        pass
                
                return grid_frame
            
            # Create grid video
            grid_video = mp.VideoClip(make_frame, duration=min([v.duration for v in videos]))
            grid_video.write_videofile(output_path, fps=fps)
            
            # Close videos
            for video in videos:
                video.close()
            
            logger.info(f"Video grid saved: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error creating video grid: {e}")
            raise
    
    def add_audio_to_video(self, video_path, audio_path, output_path=None):
        """
        Add audio to a video
        
        Args:
            video_path (str): Path to the video file
            audio_path (str): Path to the audio file
            output_path (str): Path to save the output video
            
        Returns:
            str: Path to the output video with audio
        """
        try:
            if output_path is None:
                output_path = video_path.replace('.mp4', '_with_audio.mp4')
            
            # Load video and audio
            video = VideoFileClip(video_path)
            audio = AudioFileClip(audio_path)
            
            # Set audio duration to match video
            audio = audio.set_duration(video.duration)
            
            # Combine video and audio
            final_video = video.set_audio(audio)
            
            # Save
            final_video.write_videofile(output_path)
            
            # Close clips
            video.close()
            audio.close()
            
            logger.info(f"Audio added to video: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error adding audio to video: {e}")
            raise

def main():
    parser = argparse.ArgumentParser(description="Text-to-Video Generation")
    parser.add_argument("--prompt", type=str, required=True, help="Text prompt for video generation")
    parser.add_argument("--output", type=str, default="output.mp4", help="Output video file path")
    parser.add_argument("--model", type=str, default="damo-vilab/text-to-video-ms-1.7b", help="Model to use")
    parser.add_argument("--style", type=str, default="realistic", 
                       choices=["realistic", "artistic", "cartoon", "anime", "cinematic"], 
                       help="Style for video generation")
    parser.add_argument("--frames", type=int, default=16, help="Number of frames")
    parser.add_argument("--fps", type=int, default=8, help="Frames per second")
    parser.add_argument("--width", type=int, default=256, help="Video width")
    parser.add_argument("--height", type=int, default=256, help="Video height")
    parser.add_argument("--steps", type=int, default=50, help="Number of inference steps")
    parser.add_argument("--guidance", type=float, default=7.5, help="Guidance scale")
    parser.add_argument("--seed", type=int, default=None, help="Random seed")
    parser.add_argument("--analyze", action="store_true", help="Analyze the generated video")
    
    args = parser.parse_args()
    
    try:
        # Initialize generator
        generator = TextToVideoGenerator(model_name=args.model)
        
        # Generate video
        if args.style != "realistic":
            output_path = generator.generate_video_with_style(
                args.prompt, args.style, args.output, args.frames, args.fps,
                args.width, args.height, args.steps, args.guidance
            )
        else:
            output_path = generator.generate_video(
                args.prompt, args.output, args.frames, args.fps,
                args.width, args.height, args.steps, args.guidance, args.seed
            )
        
        # Analyze if requested
        if args.analyze and output_path:
            generator.analyze_video(output_path)
        
        print(f"Video generated successfully: {output_path}")
        
    except Exception as e:
        logger.error(f"Error in main execution: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
