#!/usr/bin/env python3
"""
Enhanced realistic prompt generation system for "Beneath the Surface" campaign.
This version analyzes uploaded photos in extreme detail to generate images that 
look exactly like the person in the source photo.

Focus: Maximum resemblance and personalization for campaign impact.
"""

import os
import json
import uuid
import requests
from pathlib import Path
from datetime import datetime
import openai
from dotenv import load_dotenv

load_dotenv()

class RealisticCampaignGenerator:
    """Enhanced generator focused on realistic resemblance to uploaded photos."""
    
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.base_output_dir = Path("../faces")
        
        # Enhanced settings for maximum realism
        self.image_settings = {
            "model": "dall-e-3",
            "size": "1024x1024", 
            "quality": "hd",
            "style": "natural",  # Natural for more realistic photos
            "n": 1
        }
    
    def detailed_facial_analysis(self, image_path: str) -> dict:
        """
        Perform extremely detailed facial analysis to capture every feature
        for maximum resemblance in generated images.
        """
        try:
            print(f"🔍 Performing detailed facial analysis: {image_path}")
            
            # Read and encode image
            with open(image_path, 'rb') as image_file:
                import base64
                image_data = base64.b64encode(image_file.read()).decode('utf-8')
            
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "user", 
                        "content": [
                            {
                                "type": "text",
                                "text": """Perform an extremely detailed facial analysis for AI image generation that must look exactly like this person. I need precise descriptions for every facial feature to ensure maximum resemblance.

Analyze and describe in this exact JSON format:
{
    "basic_demographics": {
        "age_group": "specific age range like mid-30s",
        "gender_presentation": "masculine/feminine/androgynous",
        "ethnicity": "detailed ethnic description"
    },
    "facial_structure": {
        "face_shape": "oval/round/square/rectangular/heart/diamond",
        "jawline": "strong/soft/angular/rounded/defined",
        "chin": "prominent/receding/cleft/rounded/pointed",
        "cheekbones": "high/low/prominent/subtle",
        "forehead": "broad/narrow/high/low"
    },
    "eyes": {
        "shape": "almond/round/hooded/deep-set/wide-set",
        "color": "exact eye color",
        "eyebrows": "thick/thin/arched/straight/bushy",
        "eye_spacing": "close-set/wide-set/normal"
    },
    "nose": {
        "shape": "straight/aquiline/button/broad/narrow",
        "bridge": "high/low/straight/curved",
        "tip": "pointed/rounded/bulbous/upturned"
    },
    "mouth_and_lips": {
        "lip_fullness": "full/thin/medium",
        "mouth_width": "wide/narrow/proportional",
        "lip_shape": "bow-shaped/straight/asymmetrical"
    },
    "hair": {
        "color": "exact hair color",
        "texture": "straight/wavy/curly/coarse/fine",
        "style": "detailed current hairstyle",
        "coverage": "full/receding/thinning"
    },
    "skin": {
        "tone": "exact skin color/undertone",
        "texture": "smooth/textured/freckled",
        "facial_hair": "clean-shaven/beard/mustache/stubble with details"
    },
    "distinctive_features": [
        "Any unique features, marks, or characteristics"
    ],
    "expression": {
        "current_expression": "neutral/slight smile/serious",
        "eye_expression": "direct/warm/intense/gentle"
    },
    "photo_context": {
        "lighting": "natural/artificial/soft/harsh",
        "angle": "straight-on/slight angle/profile",
        "background": "description of current background"
    }
}

Be extremely specific about every detail - this analysis will be used to generate AI images that must be recognizable as the same person."""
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
                max_tokens=800
            )
            
            analysis_text = response.choices[0].message.content
            print(f"📊 Detailed analysis received")
            
            # Extract JSON from response
            import re
            json_match = re.search(r'\{.*\}', analysis_text, re.DOTALL)
            if json_match:
                analysis_data = json.loads(json_match.group())
                return analysis_data
            else:
                raise ValueError("Could not extract detailed analysis JSON")
                
        except Exception as e:
            print(f"❌ Detailed analysis failed: {e}")
            return self._fallback_detailed_analysis()
    
    def _fallback_detailed_analysis(self) -> dict:
        """Fallback analysis with detailed structure."""
        return {
            "basic_demographics": {
                "age_group": "mid-30s",
                "gender_presentation": "masculine",
                "ethnicity": "European features"
            },
            "facial_structure": {
                "face_shape": "oval",
                "jawline": "defined",
                "chin": "rounded",
                "cheekbones": "subtle",
                "forehead": "broad"
            },
            "eyes": {
                "shape": "almond",
                "color": "brown",
                "eyebrows": "medium thickness",
                "eye_spacing": "normal"
            },
            "nose": {
                "shape": "straight",
                "bridge": "medium",
                "tip": "rounded"
            },
            "mouth_and_lips": {
                "lip_fullness": "medium",
                "mouth_width": "proportional",
                "lip_shape": "straight"
            },
            "hair": {
                "color": "dark brown",
                "texture": "straight",
                "style": "short styled",
                "coverage": "full"
            },
            "skin": {
                "tone": "light with warm undertones",
                "texture": "smooth",
                "facial_hair": "light stubble"
            },
            "distinctive_features": [],
            "expression": {
                "current_expression": "neutral",
                "eye_expression": "direct"
            },
            "photo_context": {
                "lighting": "natural indoor",
                "angle": "straight-on",
                "background": "indoor setting"
            }
        }
    
    def create_realistic_prompts(self, analysis: dict) -> dict:
        """
        Generate extremely detailed prompts that will produce images 
        recognizable as the same person from the uploaded photo.
        """
        
        # Extract key features for prompt construction
        demographics = analysis["basic_demographics"]
        structure = analysis["facial_structure"] 
        eyes = analysis["eyes"]
        nose = analysis["nose"]
        mouth = analysis["mouth_and_lips"]
        hair = analysis["hair"]
        skin = analysis["skin"]
        expression = analysis["expression"]
        
        # Build comprehensive feature descriptions
        face_description = f"""{demographics['age_group']} {demographics['gender_presentation']} person with {demographics['ethnicity']}, {structure['face_shape']} face shape, {structure['jawline']} jawline, {structure['chin']} chin, {structure['cheekbones']} cheekbones"""
        
        eye_description = f"""{eyes['shape']} {eyes['color']} eyes with {eyes['eyebrows']} eyebrows, {eyes['eye_spacing']} eye spacing"""
        
        nose_description = f"""{nose['shape']} nose with {nose['bridge']} bridge and {nose['tip']} tip"""
        
        mouth_description = f"""{mouth['lip_fullness']} lips, {mouth['mouth_width']} mouth, {mouth['lip_shape']} lip shape"""
        
        hair_description = f"""{hair['color']} {hair['texture']} hair in {hair['style']} style with {hair['coverage']} coverage"""
        
        skin_description = f"""{skin['tone']} skin with {skin['texture']} texture, {skin['facial_hair']}"""
        
        expression_description = f"""{expression['current_expression']} expression with {expression['eye_expression']} gaze"""
        
        # Create ultra-realistic prompts
        prompts = {
            "phase1_realistic_portrait": f"""Photorealistic professional portrait of specific individual: {face_description}, {eye_description}, {nose_description}, {mouth_description}, {hair_description}, {skin_description}, {expression_description}. Studio lighting, solid black background, direct camera gaze, headshot photography, exact facial feature match, high detail skin texture, natural lighting, professional photography quality, centered composition, 85mm portrait lens aesthetic.""",
            
            "phase2_matching_skull": f"""Medical anatomical illustration of human skull corresponding exactly to {structure['face_shape']} face shape with {structure['jawline']} jaw structure, {structure['chin']} chin formation, {structure['cheekbones']} cheekbone structure, {structure['forehead']} forehead. Frontal view, white bone structure on solid black background, scientific medical diagram, anatomical accuracy matching facial structure, educational reference quality, medical textbook illustration style.""",
            
            "phase3_seamless_combination": f"""Split-face anti-racism campaign image: LEFT HALF - photorealistic portrait of the exact same {face_description} with {eye_description}, {nose_description}, {hair_description}, {skin_description}, {expression_description}; RIGHT HALF - anatomical skull bones matching the same facial structure. Perfect vertical center division at nose bridge, seamless integration, identical facial proportions, studio lighting, solid black background, "Beneath the Surface" campaign style showing human equality, educational demonstration that different faces have same foundation."""
        }
        
        return prompts
    
    def generate_realistic_campaign_images(self, image_path: str) -> str:
        """
        Complete pipeline for generating realistic campaign images that look 
        exactly like the person in the uploaded photo.
        """
        print(f"🎯 Starting realistic 'Beneath the Surface' generation")
        print(f"📸 Source image: {image_path}")
        
        # Step 1: Detailed facial analysis
        analysis = self.detailed_facial_analysis(image_path)
        
        # Step 2: Create session folder
        session_id = str(uuid.uuid4())[:8]
        session_dir = self.base_output_dir / f"realistic-{session_id}"
        session_dir.mkdir(parents=True, exist_ok=True)
        (session_dir / "source").mkdir(exist_ok=True)
        (session_dir / "generated").mkdir(exist_ok=True)
        (session_dir / "metadata").mkdir(exist_ok=True)
        
        print(f"📁 Session: {session_dir}")
        
        # Step 3: Copy source image
        source_target = session_dir / "source" / "original.jpeg"
        import shutil
        shutil.copy2(image_path, source_target)
        
        # Step 4: Generate realistic prompts
        prompts = self.create_realistic_prompts(analysis)
        
        # Step 5: Generate images with enhanced realism focus
        results = {}
        for phase, prompt in prompts.items():
            try:
                print(f"\n🎨 Generating {phase}...")
                print(f"📝 Prompt: {prompt[:100]}...")
                
                response = self.client.images.generate(
                    prompt=prompt,
                    **self.image_settings
                )
                
                # Download and save
                image_url = response.data[0].url
                image_response = requests.get(image_url)
                image_response.raise_for_status()
                
                image_path_result = session_dir / "generated" / f"{phase}.png"
                with open(image_path_result, 'wb') as f:
                    f.write(image_response.content)
                
                # Save metadata
                metadata = {
                    "phase": phase,
                    "prompt": prompt,
                    "image_url": image_url,
                    "detailed_analysis": analysis,
                    "settings": self.image_settings,
                    "generated_at": datetime.now().isoformat(),
                    "realism_focus": True
                }
                
                metadata_path = session_dir / "metadata" / f"{phase}_metadata.json"
                with open(metadata_path, 'w') as f:
                    json.dump(metadata, f, indent=2)
                
                results[phase] = str(image_path_result)
                print(f"✅ {phase} completed: {image_path_result}")
                
            except Exception as e:
                print(f"❌ {phase} failed: {e}")
                results[phase] = None
        
        # Step 6: Create detailed review
        self.create_realistic_review(session_dir, analysis, results, session_id)
        
        success_count = len([r for r in results.values() if r])
        print(f"\n🎉 Realistic generation completed!")
        print(f"✅ Generated {success_count}/{len(results)} realistic campaign images")
        print(f"📁 Review in: {session_dir}")
        
        return str(session_dir)
    
    def create_realistic_review(self, session_dir: Path, analysis: dict, 
                              results: dict, session_id: str):
        """Create detailed review focused on realism and resemblance."""
        
        review_path = session_dir / "REALISTIC_REVIEW.md"
        with open(review_path, 'w') as f:
            f.write(f"""# Realistic Campaign Generation Review
## Session: realistic-{session_id}

### "Beneath the Surface" - Maximum Resemblance Campaign
**Focus**: Generate images that look exactly like the uploaded person  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

### Detailed Facial Analysis Results
#### Basic Demographics
- **Age**: {analysis['basic_demographics']['age_group']}
- **Presentation**: {analysis['basic_demographics']['gender_presentation']}
- **Ethnicity**: {analysis['basic_demographics']['ethnicity']}

#### Facial Structure
- **Shape**: {analysis['facial_structure']['face_shape']}
- **Jawline**: {analysis['facial_structure']['jawline']}
- **Chin**: {analysis['facial_structure']['chin']}
- **Cheekbones**: {analysis['facial_structure']['cheekbones']}

#### Eyes
- **Shape**: {analysis['eyes']['shape']}
- **Color**: {analysis['eyes']['color']}
- **Eyebrows**: {analysis['eyes']['eyebrows']}

#### Hair
- **Color**: {analysis['hair']['color']}
- **Texture**: {analysis['hair']['texture']}
- **Style**: {analysis['hair']['style']}

#### Skin
- **Tone**: {analysis['skin']['tone']}
- **Facial Hair**: {analysis['skin']['facial_hair']}

### Generation Results (Realism Focus)
""")
            
            for phase, result in results.items():
                status = "✅ SUCCESS" if result else "❌ FAILED"
                f.write(f"- **{phase}**: {status}\n")
            
            success_rate = len([r for r in results.values() if r]) / len(results)
            f.write(f"""
### Realism Success Rate: {success_rate:.1%}

### Campaign Message Enhanced
By creating images that look exactly like the uploaded person, we demonstrate:
- **Personal Connection**: "This could be me"
- **Individual Recognition**: Exact feature matching
- **Universal Truth**: "Different faces, same foundation"
- **Powerful Impact**: Personal + anatomical similarity

### Quality Check
Compare generated images with source photo for:
- [ ] Facial structure match
- [ ] Eye color and shape accuracy  
- [ ] Hair color and style resemblance
- [ ] Skin tone consistency
- [ ] Overall recognizability as same person

### Campaign Use
These personalized images are ready for:
- Social media sharing with personal impact
- Educational demonstrations of human equality
- Community gallery with recognizable participants
- Anti-racism messaging with personal connection
""")

def main():
    """Test realistic generation with the uploaded image."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Generate realistic campaign images")
    parser.add_argument("--input", required=True, help="Path to source image")
    
    args = parser.parse_args()
    
    if not Path(args.input).exists():
        print(f"❌ Source image not found: {args.input}")
        return 1
    
    generator = RealisticCampaignGenerator()
    session_dir = generator.generate_realistic_campaign_images(args.input)
    
    print(f"\n🎯 Realistic campaign images generated!")
    print(f"📸 Compare with source to verify resemblance")
    print(f"📁 Results: {session_dir}")
    
    return 0

if __name__ == "__main__":
    exit(main())
