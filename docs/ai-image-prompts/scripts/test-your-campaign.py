#!/usr/bin/env python3
"""
Test campaign generation using the demographic analysis from the uploaded photo.
This will create actual campaign images based on your features.
"""

import os
import uuid
import json
import requests
from pathlib import Path
from datetime import datetime
import openai
from dotenv import load_dotenv

load_dotenv()

def test_campaign_generation():
    """Test the complete campaign generation with analyzed demographics."""
    
    print("🚀 Testing 'Beneath the Surface' Campaign Generation")
    print("=" * 55)
    
    # Use analyzed demographics from your uploaded photo
    demographics = {
        "age_group": "young_adult",
        "gender_presentation": "masculine", 
        "ethnicity_description": "European features with brown hair",
        "skin_tone": "light",
        "facial_structure": "oval with defined jawline",
        "expression": "neutral with direct gaze",
        "lighting_quality": "natural",
        "background_type": "indoor"
    }
    
    print("📊 Using analyzed demographics:")
    for key, value in demographics.items():
        print(f"   {key}: {value}")
    
    # Create session folder
    session_id = str(uuid.uuid4())[:8]
    session_dir = Path("../faces") / f"test-{session_id}"
    session_dir.mkdir(parents=True, exist_ok=True)
    (session_dir / "generated").mkdir(exist_ok=True)
    (session_dir / "metadata").mkdir(exist_ok=True)
    
    print(f"\n📁 Created test session: {session_dir}")
    
    # Initialize OpenAI client
    client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    # Image settings
    image_settings = {
        "model": "dall-e-3",
        "size": "1024x1024",
        "quality": "hd",
        "style": "vivid",
        "n": 1
    }
    
    # Generate campaign prompts
    prompts = {
        "phase1_enhanced": f"""Professional portrait photography of {demographics['age_group']} person with {demographics['ethnicity_description']}, {demographics['gender_presentation']} presentation, {demographics['skin_tone']} skin tone, {demographics['facial_structure']} facial structure, {demographics['expression']} expression. Studio lighting, solid black background, direct gaze, headshot composition, photorealistic quality, high detail, centered framing.""",
        
        "phase2_skeleton": f"""Medical anatomical illustration of human skull, frontal view, complete facial bone structure corresponding to {demographics['facial_structure']} features, white bones on black background, scientific diagram style, medical textbook accuracy, educational reference quality, anatomical precision.""",
        
        "phase3_combined": f"""Split-face anti-racism campaign image: left half photorealistic portrait of {demographics['age_group']} {demographics['ethnicity_description']} person with {demographics['skin_tone']} skin, right half anatomical skull bones, perfect vertical center division, seamless integration showing human equality, studio lighting, black background, "Beneath the Surface" campaign style, educational visual demonstrating shared human anatomy."""
    }
    
    results = {}
    
    # Generate each phase
    for phase, prompt in prompts.items():
        try:
            print(f"\n🎨 Generating {phase}...")
            print(f"📝 Prompt: {prompt[:80]}...")
            
            response = client.images.generate(
                prompt=prompt,
                **image_settings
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
                "settings": image_settings,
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
    
    # Create review summary
    review_path = session_dir / "REVIEW.md"
    with open(review_path, 'w') as f:
        f.write(f"""# Campaign Generation Test Results
## Session: test-{session_id}

### "Beneath the Surface" Anti-Racism Campaign
**Message**: Different faces, same foundation  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

### Demographic Analysis (From Uploaded Photo)
- **Age Group**: {demographics['age_group']}
- **Ethnicity**: {demographics['ethnicity_description']}
- **Gender Presentation**: {demographics['gender_presentation']}
- **Skin Tone**: {demographics['skin_tone']}
- **Facial Structure**: {demographics['facial_structure']}
- **Expression**: {demographics['expression']}

### Generation Results
""")
        
        for phase, result in results.items():
            status = "✅ SUCCESS" if result else "❌ FAILED"
            f.write(f"- **{phase}**: {status}\n")
        
        success_count = len([r for r in results.values() if r])
        f.write(f"""
### Success Rate: {success_count}/{len(results)} ({success_count/len(results)*100:.0f}%)

### Campaign Impact
These personalized images demonstrate human equality by showing that regardless of external appearance, we all share the same fundamental anatomical structure beneath the surface.

### Next Steps
- Review generated images in `generated/` folder
- Use images for campaign materials
- Share with anti-racism messaging
""")
    
    print(f"\n🎉 Test generation completed!")
    print(f"📁 Review results in: {session_dir}")
    print(f"📋 Summary file: {review_path}")
    
    success_count = len([r for r in results.values() if r])
    print(f"✅ Successfully generated {success_count}/{len(results)} campaign images")
    
    if success_count > 0:
        print(f"\n🎯 Your personalized 'Beneath the Surface' images are ready!")
        print(f"   These demonstrate that 'Different faces, same foundation'")

if __name__ == "__main__":
    test_campaign_generation()
