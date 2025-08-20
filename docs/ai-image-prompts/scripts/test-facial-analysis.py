#!/usr/bin/env python3
"""
Test and refine the facial analysis for maximum realism.
This script will help us perfect the prompt generation for exact resemblance.
"""

import os
import json
import openai
from dotenv import load_dotenv

load_dotenv()

def test_facial_analysis(image_path: str):
    """Test the facial analysis and improve prompt generation."""
    
    print("🔍 Testing Enhanced Facial Analysis")
    print("=" * 50)
    
    client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
    
    try:
        # Read and encode image
        with open(image_path, 'rb') as image_file:
            import base64
            image_data = base64.b64encode(image_file.read()).decode('utf-8')
        
        print(f"📸 Analyzing: {image_path}")
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text", 
                            "text": """Analyze this person's face in extreme detail for AI image generation. I need descriptions so specific that DALL-E 3 will generate images that look exactly like this person.

Describe every facial feature precisely:

**BASIC INFO:**
- Age: (specific range like "mid-30s")
- Gender presentation: (masculine/feminine/androgynous)
- Ethnicity: (detailed description)

**FACE STRUCTURE:**
- Face shape: (oval/round/square/rectangular)
- Jawline: (strong/soft/angular/defined)
- Chin: (prominent/rounded/cleft/square)
- Cheekbones: (high/subtle/prominent)

**EYES:**
- Shape: (almond/round/hooded/deep-set)
- Color: (exact color)
- Eyebrows: (thick/thin/arched/straight - be specific)
- Expression: (direct/warm/intense)

**NOSE:**
- Overall shape: (straight/aquiline/broad/narrow)
- Bridge: (high/low/straight)
- Tip: (pointed/rounded/bulbous)

**MOUTH:**
- Lip fullness: (full/thin/medium)
- Shape: (bow-shaped/straight/wide)

**HAIR:**
- Color: (exact shade)
- Texture: (straight/wavy/curly)
- Style: (detailed current style)
- Hairline: (straight/receding/widow's peak)

**SKIN:**
- Tone: (exact skin color)
- Texture: (smooth/textured)
- Facial hair: (clean-shaven/stubble/beard - be specific)

**DISTINCTIVE FEATURES:**
- Any unique characteristics that make this person recognizable

Please be extremely specific about every detail. This analysis will create AI prompts that must generate recognizable images of this exact person."""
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
            max_tokens=600
        )
        
        analysis = response.choices[0].message.content
        print("\n📊 DETAILED ANALYSIS RESULTS:")
        print("=" * 50)
        print(analysis)
        
        # Create enhanced prompts based on analysis
        print("\n🎨 GENERATING ENHANCED PROMPTS:")
        print("=" * 50)
        
        # This would be extracted from the analysis above
        # For now, creating example enhanced prompts
        enhanced_prompts = {
            "ultra_realistic_portrait": f"""Photorealistic professional headshot portrait of specific individual based on detailed analysis: {analysis[:200]}... Studio lighting, solid black background, direct eye contact with camera, high-resolution skin detail, natural expression, professional photography quality, 85mm portrait lens, centered composition, exact facial feature reproduction.""",
            
            "matching_skull_anatomy": """Medical anatomical diagram of human skull in frontal view, white bone structure on solid black background, corresponding to analyzed facial structure, scientific accuracy, educational reference quality, medical textbook illustration style.""",
            
            "seamless_face_skeleton_split": f"""Anti-racism campaign split-face image: LEFT HALF - exact photorealistic reproduction of analyzed individual with all specific facial features, RIGHT HALF - corresponding anatomical skull bones, perfect vertical division, seamless blend, studio lighting, black background, "Beneath the Surface" campaign demonstrating human equality."""
        }
        
        for phase, prompt in enhanced_prompts.items():
            print(f"\n📝 {phase.upper()}:")
            print(f"   {prompt[:150]}...")
        
        return analysis, enhanced_prompts
        
    except Exception as e:
        print(f"❌ Analysis failed: {e}")
        return None, None

def main():
    """Test facial analysis with the uploaded image."""
    image_path = "/Users/victorsaly/Documents/StormDev/FaceCampaign/faces/Image.jpeg"
    
    if not os.path.exists(image_path):
        print(f"❌ Image not found: {image_path}")
        return 1
    
    analysis, prompts = test_facial_analysis(image_path)
    
    if analysis:
        print(f"\n✅ Analysis completed successfully!")
        print(f"🎯 Enhanced prompts generated for maximum resemblance")
        
        # Save results for review
        results_dir = "/Users/victorsaly/Documents/StormDev/FaceCampaign/docs/ai-image-prompts/faces"
        os.makedirs(results_dir, exist_ok=True)
        
        with open(f"{results_dir}/detailed_analysis.txt", 'w') as f:
            f.write("DETAILED FACIAL ANALYSIS FOR REALISTIC GENERATION\n")
            f.write("=" * 60 + "\n\n")
            f.write(analysis)
            f.write("\n\nENHANCED PROMPTS:\n")
            f.write("=" * 30 + "\n")
            for phase, prompt in prompts.items():
                f.write(f"\n{phase}:\n{prompt}\n")
        
        print(f"📄 Analysis saved to: {results_dir}/detailed_analysis.txt")
    
    return 0

if __name__ == "__main__":
    exit(main())
