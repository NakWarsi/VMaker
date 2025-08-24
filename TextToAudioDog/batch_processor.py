#!/usr/bin/env python3
"""
Batch Text-to-Audio Processor
Process multiple text inputs and generate audio files in bulk
"""

import os
import json
import csv
import pandas as pd
from pathlib import Path
from text_to_audio import TextToAudioGenerator
import logging
from datetime import datetime
import argparse
from tqdm import tqdm

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class BatchAudioProcessor:
    def __init__(self, model_name="facebook/mms-tts-eng", output_dir="batch_output"):
        """
        Initialize the batch processor
        
        Args:
            model_name (str): TTS model to use
            output_dir (str): Directory to save generated audio files
        """
        self.model_name = model_name
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        
        # Initialize the generator
        self.generator = TextToAudioGenerator(model_name=model_name)
        
        # Create subdirectories
        (self.output_dir / "speech").mkdir(exist_ok=True)
        (self.output_dir / "music").mkdir(exist_ok=True)
        (self.output_dir / "logs").mkdir(exist_ok=True)
        
        logger.info(f"Batch processor initialized with model: {model_name}")
        logger.info(f"Output directory: {self.output_dir}")
    
    def process_text_file(self, input_file, file_format="txt", emotion="neutral"):
        """
        Process a text file containing multiple lines
        
        Args:
            input_file (str): Path to input text file
            file_format (str): Format of input file ('txt', 'csv', 'json')
            emotion (str): Emotion to apply to all speech generation
        """
        input_path = Path(input_file)
        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_file}")
        
        logger.info(f"Processing {file_format} file: {input_file}")
        
        texts = []
        
        if file_format == "txt":
            with open(input_file, 'r', encoding='utf-8') as f:
                texts = [line.strip() for line in f if line.strip()]
        
        elif file_format == "csv":
            df = pd.read_csv(input_file)
            if 'text' in df.columns:
                texts = df['text'].dropna().tolist()
            else:
                texts = df.iloc[:, 0].dropna().tolist()
        
        elif file_format == "json":
            with open(input_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                if isinstance(data, list):
                    texts = [item.get('text', str(item)) for item in data]
                elif isinstance(data, dict):
                    texts = [data.get('text', str(data))]
        
        return self.process_texts(texts, emotion)
    
    def process_texts(self, texts, emotion="neutral"):
        """
        Process a list of texts
        
        Args:
            texts (list): List of text strings to process
            emotion (str): Emotion to apply to speech generation
        """
        results = []
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        logger.info(f"Processing {len(texts)} texts with emotion: {emotion}")
        
        for i, text in enumerate(tqdm(texts, desc="Generating audio")):
            try:
                # Generate filename
                safe_text = "".join(c for c in text[:30] if c.isalnum() or c in (' ', '-', '_')).rstrip()
                safe_text = safe_text.replace(' ', '_')
                filename = f"{timestamp}_{i+1:03d}_{safe_text}.wav"
                output_path = self.output_dir / "speech" / filename
                
                # Generate speech
                result_path = self.generator.generate_audio_with_emotion(
                    text, emotion, str(output_path)
                )
                
                # Analyze audio
                analysis = self.generator.analyze_audio(result_path)
                
                results.append({
                    'index': i + 1,
                    'text': text,
                    'emotion': emotion,
                    'output_file': str(output_path),
                    'duration': analysis['duration'],
                    'rms_energy': analysis['rms_energy'],
                    'spectral_centroid': analysis['spectral_centroid'],
                    'status': 'success'
                })
                
                logger.info(f"Generated audio {i+1}/{len(texts)}: {filename}")
                
            except Exception as e:
                logger.error(f"Error processing text {i+1}: {e}")
                results.append({
                    'index': i + 1,
                    'text': text,
                    'emotion': emotion,
                    'output_file': '',
                    'duration': 0,
                    'rms_energy': 0,
                    'spectral_centroid': 0,
                    'status': f'error: {str(e)}'
                })
        
        # Save results
        self._save_results(results, timestamp)
        return results
    
    def process_music_descriptions(self, descriptions, duration=10):
        """
        Process a list of music descriptions
        
        Args:
            descriptions (list): List of music descriptions
            duration (int): Duration for each music piece
        """
        results = []
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        logger.info(f"Processing {len(descriptions)} music descriptions")
        
        for i, description in enumerate(tqdm(descriptions, desc="Generating music")):
            try:
                # Generate filename
                safe_desc = "".join(c for c in description[:30] if c.isalnum() or c in (' ', '-', '_')).rstrip()
                safe_desc = safe_desc.replace(' ', '_')
                filename = f"{timestamp}_{i+1:03d}_{safe_desc}.wav"
                output_path = self.output_dir / "music" / filename
                
                # Generate music
                result_path = self.generator.generate_music_from_text(
                    description, str(output_path), duration
                )
                
                if result_path:
                    results.append({
                        'index': i + 1,
                        'description': description,
                        'duration': duration,
                        'output_file': str(output_path),
                        'status': 'success'
                    })
                    logger.info(f"Generated music {i+1}/{len(descriptions)}: {filename}")
                else:
                    results.append({
                        'index': i + 1,
                        'description': description,
                        'duration': duration,
                        'output_file': '',
                        'status': 'error: AudioCraft not available'
                    })
                
            except Exception as e:
                logger.error(f"Error processing music description {i+1}: {e}")
                results.append({
                    'index': i + 1,
                    'description': description,
                    'duration': duration,
                    'output_file': '',
                    'status': f'error: {str(e)}'
                })
        
        # Save results
        self._save_results(results, timestamp, "music")
        return results
    
    def _save_results(self, results, timestamp, type_="speech"):
        """Save processing results to CSV and JSON files"""
        
        # Save as CSV
        csv_path = self.output_dir / "logs" / f"{type_}_results_{timestamp}.csv"
        df = pd.DataFrame(results)
        df.to_csv(csv_path, index=False)
        
        # Save as JSON
        json_path = self.output_dir / "logs" / f"{type_}_results_{timestamp}.json"
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        # Generate summary
        summary = {
            'timestamp': timestamp,
            'total_items': len(results),
            'successful': len([r for r in results if r['status'] == 'success']),
            'failed': len([r for r in results if r['status'] != 'success']),
            'model_used': self.model_name,
            'type': type_
        }
        
        if type_ == "speech" and results:
            successful_results = [r for r in results if r['status'] == 'success']
            if successful_results:
                summary['avg_duration'] = sum(r['duration'] for r in successful_results) / len(successful_results)
                summary['avg_rms_energy'] = sum(r['rms_energy'] for r in successful_results) / len(successful_results)
        
        summary_path = self.output_dir / "logs" / f"{type_}_summary_{timestamp}.json"
        with open(summary_path, 'w', encoding='utf-8') as f:
            json.dump(summary, f, indent=2)
        
        logger.info(f"Results saved to {csv_path} and {json_path}")
        logger.info(f"Summary: {summary['successful']}/{summary['total_items']} successful")
    
    def create_sample_inputs(self):
        """Create sample input files for testing"""
        
        # Sample texts for speech
        sample_texts = [
            "Welcome to the AI audio generation system.",
            "This is a test of the text-to-speech functionality.",
            "The quick brown fox jumps over the lazy dog.",
            "Artificial intelligence is transforming the world.",
            "Music and technology come together in amazing ways."
        ]
        
        # Save as text file
        txt_path = self.output_dir / "sample_texts.txt"
        with open(txt_path, 'w', encoding='utf-8') as f:
            for text in sample_texts:
                f.write(text + '\n')
        
        # Save as CSV
        csv_path = self.output_dir / "sample_texts.csv"
        df = pd.DataFrame({'text': sample_texts})
        df.to_csv(csv_path, index=False)
        
        # Save as JSON
        json_path = self.output_dir / "sample_texts.json"
        json_data = [{'text': text} for text in sample_texts]
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2)
        
        # Sample music descriptions
        music_descriptions = [
            "A peaceful piano melody with soft strings",
            "Upbeat electronic dance music with heavy bass",
            "Classical orchestral piece with dramatic crescendos",
            "Jazz fusion with saxophone and piano",
            "Ambient nature sounds with gentle wind"
        ]
        
        music_txt_path = self.output_dir / "sample_music.txt"
        with open(music_txt_path, 'w', encoding='utf-8') as f:
            for desc in music_descriptions:
                f.write(desc + '\n')
        
        logger.info(f"Sample files created in {self.output_dir}")
        return {
            'speech_txt': str(txt_path),
            'speech_csv': str(csv_path),
            'speech_json': str(json_path),
            'music_txt': str(music_txt_path)
        }

def main():
    parser = argparse.ArgumentParser(description="Batch Text-to-Audio Processor")
    parser.add_argument("--input", type=str, help="Input file path")
    parser.add_argument("--format", type=str, default="txt", 
                       choices=["txt", "csv", "json"], help="Input file format")
    parser.add_argument("--emotion", type=str, default="neutral",
                       choices=["neutral", "happy", "sad", "angry"], help="Emotion for speech")
    parser.add_argument("--model", type=str, default="facebook/mms-tts-eng", help="TTS model to use")
    parser.add_argument("--output-dir", type=str, default="batch_output", help="Output directory")
    parser.add_argument("--music", action="store_true", help="Generate music instead of speech")
    parser.add_argument("--duration", type=int, default=10, help="Duration for music generation")
    parser.add_argument("--create-samples", action="store_true", help="Create sample input files")
    
    args = parser.parse_args()
    
    try:
        processor = BatchAudioProcessor(args.model, args.output_dir)
        
        if args.create_samples:
            sample_files = processor.create_sample_inputs()
            print("Sample files created:")
            for key, path in sample_files.items():
                print(f"  {key}: {path}")
            return 0
        
        if not args.input:
            print("Please provide an input file with --input or use --create-samples to generate sample files")
            return 1
        
        if args.music:
            # Read music descriptions
            with open(args.input, 'r', encoding='utf-8') as f:
                descriptions = [line.strip() for line in f if line.strip()]
            
            results = processor.process_music_descriptions(descriptions, args.duration)
        else:
            results = processor.process_text_file(args.input, args.format, args.emotion)
        
        print(f"Processing completed. Results saved in {args.output_dir}/logs/")
        
    except Exception as e:
        logger.error(f"Error in batch processing: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
