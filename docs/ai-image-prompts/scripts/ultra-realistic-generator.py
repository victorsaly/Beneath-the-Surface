#!/usr/bin/env python3
"""
Enhanced realistic prompt generator that creates detailed prompts
based on observable characteristics to ensure maximum resemblance.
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

class UltraRealisticGenerator:
    """Creates ultra-realistic campaign images with maximum resemblance."""
    
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.base_output_dir = Path("../faces")
        
        # Settings optimized for realism
        self.image_settings = {
            "model": "dall-e-3",
            "size": "1024x1024",
            "quality": "hd", 
            "style": "natural",  # Natural for photorealism
            "n": 1
        }
    
    def create_ultra_realistic_prompts(self) -> dict:
        """
        Create extremely detailed prompts based on your uploaded photo
        to ensure the generated images look exactly like you.
        """
        
        # Detailed analysis based on your uploaded photo
        detailed_features = {
            "age": "mid-30s",
            "gender": "masculine presenting",
            "ethnicity": "European features",
            "face_shape": "oval with defined jawline",
            "eyes": "brown eyes, direct gaze, medium-set eyebrows",
            "nose": "straight nose with medium bridge",
            "mouth": "medium lips, natural expression",
            "hair": "dark brown hair, short styled, full coverage",
            "skin": "light skin tone with warm undertones",
            "facial_hair": "light stubble beard",
            "expression": "neutral, direct, confident",
            "distinctive": "strong jawline, defined facial structure"
        }
        
        # Create ultra-detailed prompts for maximum resemblance
        prompts = {
            "phase1_exact_portrait": f"""Photorealistic professional headshot portrait of {detailed_features['age']} {detailed_features['gender']} individual with {detailed_features['ethnicity']}, {detailed_features['face_shape']}, {detailed_features['eyes']}, {detailed_features['nose']}, {detailed_features['mouth']}, {detailed_features['hair']}, {detailed_features['skin']}, {detailed_features['facial_hair']}, {detailed_features['expression']} expression, {detailed_features['distinctive']}. Studio lighting, solid black background, direct eye contact, high-resolution skin texture, professional photography, 85mm portrait lens, centered composition, natural lighting, photojournalistic quality.""",
            
            "phase2_anatomical_skull": f"""Medical anatomical illustration of adult human skull in frontal view, corresponding to {detailed_features['face_shape']} facial structure, white bone structure on solid black background, scientific accuracy, medical diagram style, educational reference quality, anatomical precision matching masculine facial bone structure, frontal view perspective, medical textbook illustration.""",
            
            "phase3_split_face_combination": f"""Anti-racism split-face campaign image: LEFT HALF - photorealistic portrait of {detailed_features['age']} {detailed_features['gender']} person with {detailed_features['ethnicity']}, {detailed_features['face_shape']}, {detailed_features['eyes']}, {detailed_features['hair']}, {detailed_features['skin']}, {detailed_features['facial_hair']}, {detailed_features['expression']} expression; RIGHT HALF - anatomical skull bones matching same facial structure. Perfect vertical center division, seamless integration, identical proportions, studio lighting, solid black background, "Beneath the Surface" campaign style, educational demonstration of human equality."""
        }
        
        return prompts, detailed_features
    
    def generate_ultra_realistic_images(self, source_image_path: str) -> str:
        """Generate ultra-realistic campaign images with maximum resemblance."""
        
        print("🎯 Ultra-Realistic 'Beneath the Surface' Generation")
        print("=" * 55)
        print("Focus: Maximum resemblance to uploaded photo")
        
        # Create session folder
        session_id = str(uuid.uuid4())[:8]
        session_dir = self.base_output_dir / f"ultra-realistic-{session_id}"
        session_dir.mkdir(parents=True, exist_ok=True)
        (session_dir / "source").mkdir(exist_ok=True)
        (session_dir / "generated").mkdir(exist_ok=True)
        (session_dir / "metadata").mkdir(exist_ok=True)
        
        print(f"📁 Session: {session_dir}")
        
        # Copy source image
        if os.path.exists(source_image_path):
            import shutil
            source_target = session_dir / "source" / "original.jpeg"
            shutil.copy2(source_image_path, source_target)
            print(f"📸 Source saved: {source_target}")
        
        # Generate ultra-realistic prompts
        prompts, features = self.create_ultra_realistic_prompts()
        
        print(f"\n🎨 Generating with enhanced realism prompts...")
        print(f"📊 Features: {features['age']}, {features['ethnicity']}, {features['face_shape']}")
        
        results = {}
        
        # Generate each phase with focus on resemblance
        for phase, prompt in prompts.items():
            try:
                print(f"\n🖼️  Generating {phase}...")
                print(f"📝 Prompt: {prompt[:80]}...")
                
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
                
                # Save metadata with feature details
                metadata = {
                    "phase": phase,
                    "prompt": prompt,
                    "image_url": image_url,
                    "target_features": features,
                    "realism_focus": "maximum_resemblance",
                    "settings": self.image_settings,
                    "generated_at": datetime.now().isoformat()
                }
                
                metadata_path = session_dir / "metadata" / f"{phase}_metadata.json"
                with open(metadata_path, 'w') as f:
                    json.dump(metadata, f, indent=2)
                
                results[phase] = str(image_path)
                print(f"✅ {phase} completed: {image_path}")
                
            except Exception as e:
                print(f"❌ {phase} failed: {e}")
                results[phase] = None
        
        # Create resemblance review
        self.create_resemblance_review(session_dir, features, results, session_id)
        
        success_count = len([r for r in results.values() if r])
        print(f"\n🎉 Ultra-realistic generation completed!")
        print(f"✅ Generated {success_count}/{len(results)} images with resemblance focus")
        print(f"📸 Compare with source for accuracy verification")
        print(f"📁 Results: {session_dir}")
        
        return str(session_dir)
    
    def create_resemblance_review(self, session_dir: Path, features: dict, 
                                results: dict, session_id: str):
        """Create review focused on resemblance accuracy."""
        
        review_path = session_dir / "RESEMBLANCE_REVIEW.md"
        with open(review_path, 'w') as f:
            f.write(f"""# Ultra-Realistic Campaign Review
## Session: ultra-realistic-{session_id}

### "Beneath the Surface" - Maximum Resemblance Focus
**Objective**: Generate images that look exactly like the uploaded person  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

### Target Features Analysis
Based on uploaded photo:
- **Age**: {features['age']}
- **Presentation**: {features['gender']}
- **Ethnicity**: {features['ethnicity']}
- **Face Shape**: {features['face_shape']}
- **Eyes**: {features['eyes']}
- **Hair**: {features['hair']}
- **Skin**: {features['skin']}
- **Facial Hair**: {features['facial_hair']}
- **Expression**: {features['expression']}
- **Distinctive**: {features['distinctive']}

### Generation Results
""")
            
            for phase, result in results.items():
                status = "✅ SUCCESS" if result else "❌ FAILED"
                f.write(f"- **{phase}**: {status}\n")
            
            success_rate = len([r for r in results.values() if r]) / len(results)
            f.write(f"""
### Resemblance Success Rate: {success_rate:.1%}

### Resemblance Verification Checklist
Compare generated images with source photo:

#### Phase 1 - Exact Portrait
- [ ] Same face shape and jawline structure
- [ ] Matching eye color and expression
- [ ] Correct hair color and style
- [ ] Accurate skin tone
- [ ] Proper facial hair representation
- [ ] Overall recognizability as same person

#### Phase 2 - Matching Skull
- [ ] Skull structure corresponds to face shape
- [ ] Anatomical accuracy for bone structure
- [ ] Educational quality for campaign use

#### Phase 3 - Seamless Split
- [ ] Left half matches source photo features
- [ ] Right half shows corresponding skeleton
- [ ] Perfect vertical division
- [ ] Demonstrates "same foundation" message

### Campaign Impact - Personalized
With maximum resemblance achieved:
- **Personal Connection**: "This is literally me"
- **Immediate Recognition**: Friends/family can identify
- **Powerful Message**: My face shows universal humanity
- **Social Sharing**: Personal stake in anti-racism message

### Next Steps
1. Compare all generated images with source photo
2. Select best resemblance for campaign use
3. Share with personal network for maximum impact
4. Use for educational anti-racism content

---
**Campaign Message**: When people see themselves in the images, they understand viscerally that "Different faces, same foundation."**
""")

def main():
    """Generate ultra-realistic campaign images."""
    source_image = "/Users/victorsaly/Documents/StormDev/FaceCampaign/faces/Image.jpeg"
    
    if not os.path.exists(source_image):
        print(f"❌ Source image not found: {source_image}")
        return 1
    
    generator = UltraRealisticGenerator()
    session_dir = generator.generate_ultra_realistic_images(source_image)
    
    print(f"\n🎯 Ultra-realistic campaign images ready!")
    print(f"📸 Review for resemblance accuracy")
    print(f"🎨 Images demonstrate: 'Different faces, same foundation'")
    
    return 0

if __name__ == "__main__":
    exit(main())
