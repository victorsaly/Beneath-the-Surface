#!/usr/bin/env python3
"""
Face-Skeleton Image Generation Script for "Beneath the Surface" Campaign

This script generates face-skeleton transformation images using DALL-E API
following the 3-phase workflow: Enhanced Portrait -> Skeleton -> Combined
"""

import os
import sys
import json
import time
import argparse
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import openai
from dotenv import load_dotenv
from PIL import Image
import requests
from io import BytesIO

# Load environment variables
load_dotenv()

class FaceSkeletonGenerator:
    def __init__(self):
        """Initialize the generator with API credentials and settings."""
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.output_dir = Path("../output")
        self.setup_directories()
        
        # Latest DALL-E 3 settings for best quality
        self.image_settings = {
            "model": "dall-e-3",  # Latest DALL-E model
            "size": os.getenv("DEFAULT_IMAGE_SIZE", "1024x1024"),
            "quality": os.getenv("DEFAULT_IMAGE_QUALITY", "hd"),  # HD for best results
            "style": os.getenv("DEFAULT_IMAGE_STYLE", "vivid"),   # Vivid for dramatic effect
            "n": int(os.getenv("DEFAULT_NUM_IMAGES", "1"))
        }
        
        # Load prompt templates
        self.templates = self.load_templates()
    
    def setup_directories(self):
        """Create output directories if they don't exist."""
        dirs = ["phase1-enhanced", "phase2-skeleton", "phase3-combined", "metadata"]
        for dir_name in dirs:
            (self.output_dir / dir_name).mkdir(parents=True, exist_ok=True)
    
    def load_templates(self) -> Dict[str, str]:
        """Load prompt templates from template files."""
        return {
            "phase1": """Professional portrait of {age_group} {gender} with {ethnicity}, solid black background, studio lighting, {expression}, photorealistic quality, centered composition, direct gaze, headshot photography""",
            
            "phase2": """Medical anatomical illustration of human skull, frontal view, complete facial bones, white bone structure, black background, scientific diagram style, medical textbook accuracy, educational reference""",
            
            "phase3": """Split-face composition: left half photorealistic human portrait, right half anatomical skull bones, perfect vertical center division, seamless integration, medical illustration meets portrait photography, studio lighting, black background, educational anti-racism visual"""
        }
    
    def analyze_input_image(self, image_path: str) -> Dict[str, str]:
        """Analyze input image to extract demographic information for prompts."""
        # For MVP, we'll use default values
        # In production, this would use computer vision for analysis
        return {
            "age_group": "young adult",
            "gender": "person", 
            "ethnicity": "diverse features",
            "expression": "neutral expression"
        }
    
    def generate_prompt(self, phase: int, demographics: Dict[str, str] = None) -> str:
        """Generate optimized prompt for specific phase."""
        if demographics is None:
            demographics = {
                "age_group": "young adult",
                "gender": "person",
                "ethnicity": "diverse features", 
                "expression": "neutral expression"
            }
        
        template = self.templates[f"phase{phase}"]
        
        if phase == 1:
            return template.format(**demographics)
        elif phase == 2:
            return template
        elif phase == 3:
            return template
        else:
            raise ValueError(f"Invalid phase: {phase}")
    
    def generate_image(self, prompt: str, phase: int, user_id: str = "test") -> Tuple[str, Dict]:
        """Generate image using DALL-E API with retry logic."""
        max_retries = 3
        
        for attempt in range(max_retries):
            try:
                print(f"Generating Phase {phase} image (attempt {attempt + 1}/{max_retries})...")
                print(f"Prompt: {prompt[:100]}...")
                
                response = self.client.images.generate(
                    prompt=prompt,
                    **self.image_settings
                )
                
                # Download and save image
                image_url = response.data[0].url
                image_path = self.download_image(image_url, phase, user_id)
                
                # Save metadata
                metadata = {
                    "user_id": user_id,
                    "phase": phase,
                    "prompt": prompt,
                    "image_url": image_url,
                    "image_path": str(image_path),
                    "generated_at": datetime.now().isoformat(),
                    "attempt": attempt + 1,
                    "settings": self.image_settings
                }
                
                self.save_metadata(metadata, phase, user_id)
                
                print(f"✅ Phase {phase} completed: {image_path}")
                return str(image_path), metadata
                
            except Exception as e:
                print(f"❌ Attempt {attempt + 1} failed: {str(e)}")
                if attempt == max_retries - 1:
                    raise e
                time.sleep(2 ** attempt)  # Exponential backoff
    
    def download_image(self, url: str, phase: int, user_id: str) -> Path:
        """Download image from URL and save to appropriate directory."""
        response = requests.get(url)
        response.raise_for_status()
        
        # Create filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{user_id}_phase{phase}_{timestamp}.png"
        
        # Determine subdirectory
        if phase == 1:
            subdir = "phase1-enhanced"
        elif phase == 2:
            subdir = "phase2-skeleton"
        elif phase == 3:
            subdir = "phase3-combined"
        else:
            subdir = "misc"
        
        file_path = self.output_dir / subdir / filename
        
        # Save image
        image = Image.open(BytesIO(response.content))
        image.save(file_path)
        
        return file_path
    
    def save_metadata(self, metadata: Dict, phase: int, user_id: str):
        """Save generation metadata for tracking and analysis."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{user_id}_phase{phase}_{timestamp}_metadata.json"
        metadata_path = self.output_dir / "metadata" / filename
        
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
    
    def process_full_workflow(self, input_image: str = None, user_id: str = "test") -> Dict[str, str]:
        """Execute complete 3-phase workflow."""
        print(f"🚀 Starting full workflow for user: {user_id}")
        
        # Analyze input image if provided
        demographics = {}
        if input_image and os.path.exists(input_image):
            print(f"📸 Analyzing input image: {input_image}")
            demographics = self.analyze_input_image(input_image)
        else:
            print("📝 Using default demographics for testing")
            demographics = {
                "age_group": "young adult",
                "gender": "person",
                "ethnicity": "diverse features",
                "expression": "neutral expression"
            }
        
        results = {}
        
        try:
            # Phase 1: Enhanced Portrait
            prompt1 = self.generate_prompt(1, demographics)
            image1_path, metadata1 = self.generate_image(prompt1, 1, user_id)
            results["phase1"] = {"path": image1_path, "metadata": metadata1}
            
            # Phase 2: Skeleton Structure
            prompt2 = self.generate_prompt(2)
            image2_path, metadata2 = self.generate_image(prompt2, 2, user_id)
            results["phase2"] = {"path": image2_path, "metadata": metadata2}
            
            # Phase 3: Combined Face-Skeleton
            prompt3 = self.generate_prompt(3)
            image3_path, metadata3 = self.generate_image(prompt3, 3, user_id)
            results["phase3"] = {"path": image3_path, "metadata": metadata3}
            
            print(f"🎉 Full workflow completed successfully!")
            print(f"📁 Results saved in: {self.output_dir}")
            
            return results
            
        except Exception as e:
            print(f"💥 Workflow failed: {str(e)}")
            raise e
    
    def test_single_phase(self, phase: int, custom_prompt: str = None) -> str:
        """Test generation of a single phase."""
        print(f"🧪 Testing Phase {phase} generation...")
        
        if custom_prompt:
            prompt = custom_prompt
        else:
            prompt = self.generate_prompt(phase)
        
        image_path, metadata = self.generate_image(prompt, phase, "test")
        return image_path

def main():
    """Main function with command line interface."""
    parser = argparse.ArgumentParser(description="Generate face-skeleton images for anti-racism campaign")
    
    parser.add_argument("--phase", type=int, choices=[1, 2, 3], 
                       help="Generate specific phase only (1=portrait, 2=skeleton, 3=combined)")
    parser.add_argument("--input", type=str, 
                       help="Input image path for analysis")
    parser.add_argument("--user-id", type=str, default="test",
                       help="User ID for file naming")
    parser.add_argument("--prompt", type=str,
                       help="Custom prompt to test")
    parser.add_argument("--test", action="store_true",
                       help="Run in test mode with default values")
    parser.add_argument("--output-dir", type=str,
                       help="Output directory (default: ../output)")
    
    args = parser.parse_args()
    
    # Validate API key
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ Error: OPENAI_API_KEY not found in environment")
        print("Please set up your .env file with your OpenAI API key")
        sys.exit(1)
    
    # Initialize generator
    generator = FaceSkeletonGenerator()
    
    # Override output directory if specified
    if args.output_dir:
        generator.output_dir = Path(args.output_dir)
        generator.setup_directories()
    
    try:
        if args.phase:
            # Single phase generation
            result = generator.test_single_phase(args.phase, args.prompt)
            print(f"✅ Generated image: {result}")
            
        elif args.test:
            # Test mode - generate all phases with defaults
            results = generator.process_full_workflow(user_id="test_" + datetime.now().strftime("%H%M%S"))
            
            print("\n📊 Test Results Summary:")
            for phase, data in results.items():
                print(f"  {phase}: {data['path']}")
            
        else:
            # Full workflow
            results = generator.process_full_workflow(args.input, args.user_id)
            
            print("\n📊 Generation Summary:")
            for phase, data in results.items():
                print(f"  {phase}: {data['path']}")
    
    except Exception as e:
        print(f"💥 Generation failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
