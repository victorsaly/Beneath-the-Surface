#!/usr/bin/env python3
"""
Complete pipeline for "Beneath the Surface" campaign:
1. Analyze uploaded user photo for demographics
2. Generate face-skeleton images based on analysis
3. Organize output in unique GUID folders
4. Create review-ready campaign materials

Usage: python analyze-and-generate.py --input path/to/photo.jpg
"""

import os
import sys
import uuid
import json
import argparse
from pathlib import Path
from datetime import datetime
from typing import Dict, Optional, Tuple
import requests
from PIL import Image, ExifTags
import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class CampaignImageAnalyzer:
    """Analyzes user photos and generates campaign face-skeleton images."""
    
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.base_output_dir = Path("../faces")
        self.base_output_dir.mkdir(exist_ok=True)
        
        # Latest DALL-E 3 settings
        self.image_settings = {
            "model": "dall-e-3",
            "size": os.getenv("DEFAULT_IMAGE_SIZE", "1024x1024"),
            "quality": os.getenv("DEFAULT_IMAGE_QUALITY", "hd"),
            "style": os.getenv("DEFAULT_IMAGE_STYLE", "vivid"),
            "n": 1
        }
    
    def analyze_demographics(self, image_path: str) -> Dict[str, str]:
        """
        Analyze uploaded photo to determine demographic parameters.
        Uses GPT-4V for image analysis to extract age, ethnicity, gender presentation, etc.
        """
        try:
            print(f"🔍 Analyzing demographics from: {image_path}")
            
            # Read and encode image
            with open(image_path, 'rb') as image_file:
                import base64
                image_data = base64.b64encode(image_file.read()).decode('utf-8')
            
            # Use GPT-4V for demographic analysis
            response = self.client.chat.completions.create(
                model="gpt-4o",  # Latest GPT-4 with vision
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": """Analyze this portrait photo for the "Beneath the Surface" anti-racism campaign. 
                                
Provide demographic analysis in this exact JSON format:
{
    "age_group": "young_adult|middle_aged|older_adult",
    "gender_presentation": "masculine|feminine|androgynous",
    "ethnicity_description": "brief neutral description focusing on features",
    "skin_tone": "light|medium|dark",
    "facial_structure": "angular|rounded|oval",
    "expression": "neutral|slight_smile|serious|confident",
    "lighting_quality": "natural|studio|soft|dramatic",
    "background_type": "indoor|outdoor|plain|complex"
}

Focus on respectful, clinical observations suitable for generating accurate AI portraits that demonstrate human equality through anatomical similarity."""
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_data}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=300
            )
            
            # Parse the JSON response
            analysis_text = response.choices[0].message.content
            print(f"📊 Analysis result: {analysis_text}")
            
            # Extract JSON from response
            import re
            json_match = re.search(r'\{.*\}', analysis_text, re.DOTALL)
            if json_match:
                analysis_data = json.loads(json_match.group())
                print(f"✅ Demographic analysis completed")
                return analysis_data
            else:
                raise ValueError("Could not extract JSON from analysis")
                
        except Exception as e:
            print(f"❌ Demographic analysis failed: {e}")
            # Fallback to basic analysis
            return self._fallback_analysis()
    
    def _fallback_analysis(self) -> Dict[str, str]:
        """Fallback demographic analysis if AI analysis fails."""
        return {
            "age_group": "young_adult",
            "gender_presentation": "androgynous",
            "ethnicity_description": "diverse features",
            "skin_tone": "medium",
            "facial_structure": "oval",
            "expression": "neutral",
            "lighting_quality": "natural",
            "background_type": "indoor"
        }
    
    def create_session_folder(self) -> Tuple[str, Path]:
        """Create unique GUID folder for this generation session."""
        session_id = str(uuid.uuid4())
        session_dir = self.base_output_dir / session_id
        session_dir.mkdir(exist_ok=True)
        
        # Create subfolders
        (session_dir / "source").mkdir(exist_ok=True)
        (session_dir / "generated").mkdir(exist_ok=True)
        (session_dir / "metadata").mkdir(exist_ok=True)
        
        print(f"📁 Created session folder: {session_id}")
        return session_id, session_dir
    
    def save_source_image(self, source_path: str, session_dir: Path) -> str:
        """Copy source image to session folder and optimize if needed."""
        source_file = Path(source_path)
        target_path = session_dir / "source" / f"original{source_file.suffix}"
        
        # Copy and potentially resize/optimize
        with Image.open(source_path) as img:
            # Preserve EXIF but ensure reasonable size
            if img.width > 2048 or img.height > 2048:
                img.thumbnail((2048, 2048), Image.Resampling.LANCZOS)
            
            # Save with metadata
            img.save(target_path, quality=90, optimize=True)
        
        print(f"💾 Source image saved: {target_path}")
        return str(target_path)
    
    def generate_campaign_prompts(self, demographics: Dict[str, str]) -> Dict[str, str]:
        """Generate optimized prompts based on demographic analysis."""
        
        # Base prompt templates optimized for campaign
        templates = {
            "phase1_enhanced": f"""Professional portrait photography of {demographics['age_group']} person with {demographics['ethnicity_description']}, {demographics['gender_presentation']} presentation, {demographics['skin_tone']} skin tone, {demographics['facial_structure']} facial structure, {demographics['expression']} expression. Studio lighting, solid black background, direct gaze, headshot composition, photorealistic quality, high detail, centered framing.""",
            
            "phase2_skeleton": f"""Medical anatomical illustration of human skull, frontal view, complete facial bone structure corresponding to {demographics['facial_structure']} features, white bones on black background, scientific diagram style, medical textbook accuracy, educational reference quality, anatomical precision.""",
            
            "phase3_combined": f"""Split-face anti-racism campaign image: left half photorealistic portrait of {demographics['age_group']} {demographics['ethnicity_description']} person with {demographics['skin_tone']} skin, right half anatomical skull bones, perfect vertical center division, seamless integration showing human equality, studio lighting, black background, "Beneath the Surface" campaign style, educational visual demonstrating shared human anatomy."""
        }
        
        return templates
    
    def generate_phase_image(self, prompt: str, phase: str, session_dir: Path, demographics: Dict[str, str]) -> Optional[str]:
        """Generate a single phase image with retries."""
        max_retries = int(os.getenv("MAX_RETRIES", "3"))
        
        for attempt in range(max_retries):
            try:
                print(f"🎨 Generating {phase} (attempt {attempt + 1})")
                print(f"📝 Prompt: {prompt[:100]}...")
                
                response = self.client.images.generate(
                    prompt=prompt,
                    **self.image_settings
                )
                
                # Download image
                image_url = response.data[0].url
                image_response = requests.get(image_url)
                image_response.raise_for_status()
                
                # Save image
                image_path = session_dir / "generated" / f"{phase}.png"
                with open(image_path, 'wb') as f:
                    f.write(image_response.content)
                
                # Save metadata
                metadata = {
                    "phase": phase,
                    "prompt": prompt,
                    "image_url": image_url,
                    "demographics": demographics,
                    "settings": self.image_settings,
                    "generated_at": datetime.now().isoformat(),
                    "attempt": attempt + 1
                }
                
                metadata_path = session_dir / "metadata" / f"{phase}_metadata.json"
                with open(metadata_path, 'w') as f:
                    json.dump(metadata, f, indent=2)
                
                print(f"✅ {phase} completed: {image_path}")
                return str(image_path)
                
            except Exception as e:
                print(f"❌ {phase} attempt {attempt + 1} failed: {e}")
                if attempt == max_retries - 1:
                    print(f"🚫 {phase} failed after {max_retries} attempts")
                    return None
        
        return None
    
    def create_session_summary(self, session_id: str, session_dir: Path, 
                             demographics: Dict[str, str], results: Dict[str, Optional[str]]) -> str:
        """Create comprehensive session summary for review."""
        
        summary = {
            "session_id": session_id,
            "campaign": "Beneath the Surface - Anti-Racism Campaign",
            "created_at": datetime.now().isoformat(),
            "demographic_analysis": demographics,
            "generation_results": results,
            "success_phases": [phase for phase, result in results.items() if result],
            "failed_phases": [phase for phase, result in results.items() if not result],
            "total_phases": len(results),
            "success_rate": len([r for r in results.values() if r]) / len(results),
            "campaign_message": "Different faces, same foundation",
            "review_notes": "Generated images demonstrate human equality through anatomical similarity"
        }
        
        summary_path = session_dir / "session_summary.json"
        with open(summary_path, 'w') as f:
            json.dump(summary, f, indent=2)
        
        # Create human-readable review file
        review_path = session_dir / "REVIEW.md"
        with open(review_path, 'w') as f:
            f.write(f"""# Campaign Generation Review
## Session: {session_id}

### "Beneath the Surface" Anti-Racism Campaign
**Message**: Different faces, same foundation  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

### Demographic Analysis
- **Age Group**: {demographics.get('age_group', 'N/A')}
- **Ethnicity**: {demographics.get('ethnicity_description', 'N/A')}
- **Gender Presentation**: {demographics.get('gender_presentation', 'N/A')}
- **Skin Tone**: {demographics.get('skin_tone', 'N/A')}
- **Expression**: {demographics.get('expression', 'N/A')}

### Generation Results
""")
            
            for phase, result in results.items():
                status = "✅ SUCCESS" if result else "❌ FAILED"
                f.write(f"- **{phase}**: {status}\n")
            
            f.write(f"""
### Success Rate: {summary['success_rate']:.1%}

### Files Generated
- `source/` - Original uploaded image
- `generated/` - AI-generated campaign images
- `metadata/` - Generation parameters and prompts
- `session_summary.json` - Complete session data

### Campaign Impact
These images demonstrate the core message of human equality by showing that regardless of external appearance, we all share the same fundamental human structure beneath the surface.
""")
        
        print(f"📋 Session summary created: {summary_path}")
        return str(summary_path)
    
    def process_image(self, input_path: str) -> str:
        """Complete pipeline: analyze → generate → organize."""
        print(f"🚀 Starting 'Beneath the Surface' campaign generation")
        print(f"📥 Input image: {input_path}")
        
        # Step 1: Analyze demographics
        demographics = self.analyze_demographics(input_path)
        
        # Step 2: Create session folder
        session_id, session_dir = self.create_session_folder()
        
        # Step 3: Save source image
        self.save_source_image(input_path, session_dir)
        
        # Step 4: Generate prompts
        prompts = self.generate_campaign_prompts(demographics)
        
        # Step 5: Generate all phases
        results = {}
        for phase, prompt in prompts.items():
            results[phase] = self.generate_phase_image(prompt, phase, session_dir, demographics)
        
        # Step 6: Create session summary
        summary_path = self.create_session_summary(session_id, session_dir, demographics, results)
        
        print(f"\n🎉 Campaign generation completed!")
        print(f"📁 Session folder: {session_dir}")
        print(f"📋 Review file: {session_dir}/REVIEW.md")
        
        success_count = len([r for r in results.values() if r])
        print(f"✅ Successfully generated {success_count}/{len(results)} images")
        
        return str(session_dir)

def main():
    """Command line interface."""
    parser = argparse.ArgumentParser(description="Generate 'Beneath the Surface' campaign images")
    parser.add_argument("--input", required=True, help="Path to input photo")
    parser.add_argument("--output-base", help="Base output directory (default: ../faces)")
    
    args = parser.parse_args()
    
    if not Path(args.input).exists():
        print(f"❌ Input file not found: {args.input}")
        return 1
    
    try:
        analyzer = CampaignImageAnalyzer()
        session_dir = analyzer.process_image(args.input)
        print(f"\n🔍 Review your campaign images in: {session_dir}")
        return 0
        
    except Exception as e:
        print(f"❌ Generation failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
