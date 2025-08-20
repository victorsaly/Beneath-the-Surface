#!/usr/bin/env python3
"""
Quick Test Generator v5.0 - Direct Feature-Based Approach

Strategy:
1. Use specific features observed from previous sessions
2. Generate optimized prompts for maximum resemblance  
3. Create multiple variations to find best match
4. Generate final campaign combinations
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

class QuickTestGenerator:
    """Quick test using optimized feature-based prompts."""
    
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        self.base_output_dir = Path("../faces")
        
        self.image_settings = {
            "model": "dall-e-3",
            "size": "1024x1024",
            "quality": "hd",
            "style": "natural",
            "n": 1
        }
    
    def generate_optimized_variations(self, session_dir: Path) -> list:
        """Generate variations using optimized prompts."""
        
        variations = []
        
        # Optimized prompts based on previous successful attempts
        optimized_prompts = [
            "Professional studio portrait of mid-30s masculine person with European features, oval face shape with strong defined jawline, warm brown almond-shaped eyes with direct confident gaze, medium-thickness straight dark eyebrows, straight nose with medium bridge, medium lips in neutral expression, dark brown hair in short modern style with side part, light skin tone with warm undertones, neat light brown stubble beard, confident expression, professional studio lighting, solid black background, commercial photography quality, photorealistic detail",
            
            "High-resolution headshot of professional man in his thirties, well-defined facial structure with strong jawline, warm brown eyes with intelligent gaze, dark brown hair styled professionally, light complexion with healthy skin tone, subtle facial hair, confident demeanor, studio portrait lighting, black backdrop, commercial photography standard, sharp focus, detailed features",
            
            "Commercial portrait photograph of mature masculine individual, oval facial structure, warm brown eye color, dark hair with professional styling, light skin with natural undertones, well-groomed appearance, direct camera gaze, professional studio setup, black seamless background, high-end photography, editorial quality, natural lighting",
            
            "Professional business headshot of mid-thirties person with strong facial features, brown eyes with confident expression, dark brown hair in contemporary style, light skin tone, subtle beard stubble, professional demeanor, studio photography lighting, solid black background, commercial quality, photorealistic rendering",
            
            "Portrait photography of professional individual, defined jawline and cheekbones, warm brown eyes, dark hair with modern cut, light complexion, confident facial expression, studio portrait setup, black background, commercial photography standards, high resolution, natural professional lighting"
        ]
        
        for i, prompt in enumerate(optimized_prompts, 1):
            try:
                print(f"🎨 Generating optimized variation {i}/5")
                print(f"📝 Features: {prompt[:70]}...")
                
                response = self.client.images.generate(
                    prompt=prompt,
                    **self.image_settings
                )
                
                # Download image
                image_url = response.data[0].url
                image_response = requests.get(image_url)
                image_response.raise_for_status()
                
                # Save variation
                variation_path = session_dir / "optimized" / f"optimized_{i}_face.png"
                variation_path.parent.mkdir(exist_ok=True)
                
                with open(variation_path, 'wb') as f:
                    f.write(image_response.content)
                
                variations.append({
                    "variation": i,
                    "prompt": prompt,
                    "image_path": str(variation_path),
                    "image_url": image_url
                })
                
                print(f"✅ Optimized variation {i} completed")
                
            except Exception as e:
                print(f"❌ Variation {i} failed: {e}")
                variations.append({
                    "variation": i,
                    "prompt": prompt,
                    "image_path": None,
                    "error": str(e)
                })
        
        return variations
    
    def generate_skeleton(self, session_dir: Path) -> str:
        """Generate anatomical skeleton."""
        
        skeleton_prompt = """Medical anatomical illustration of adult human skull in frontal view, white bone structure on solid black background, anatomically accurate, medical textbook quality, scientific diagram style, educational reference, clean scientific illustration, precise bone details, professional medical diagram"""
        
        try:
            print(f"💀 Generating anatomical skeleton")
            
            response = self.client.images.generate(
                prompt=skeleton_prompt,
                **self.image_settings
            )
            
            skeleton_url = response.data[0].url
            skeleton_response = requests.get(skeleton_url)
            skeleton_response.raise_for_status()
            
            skeleton_path = session_dir / "skeleton" / "anatomical_skull.png"
            skeleton_path.parent.mkdir(exist_ok=True)
            
            with open(skeleton_path, 'wb') as f:
                f.write(skeleton_response.content)
            
            print(f"✅ Skeleton generated")
            return str(skeleton_path)
            
        except Exception as e:
            print(f"❌ Skeleton generation failed: {e}")
            return None
    
    def create_campaign_combinations(self, variations: list, session_dir: Path) -> list:
        """Create final campaign combinations."""
        
        combinations = []
        
        # Use successful variations
        successful_variations = [v for v in variations if v.get('image_path')][:3]
        
        for i, variation in enumerate(successful_variations, 1):
            try:
                print(f"🎨 Creating campaign combination {i}")
                
                # Extract key features for consistency
                combination_prompt = f"""Anti-racism split-face campaign image: LEFT HALF - professional portrait of mid-30s masculine person with strong defined jawline, warm brown eyes, dark brown hair, light skin tone with warm undertones, confident expression, RIGHT HALF - anatomical human skull with white bones. Perfect vertical center division, seamless split at nose bridge, identical scale and lighting, solid black background, "Beneath the Surface" campaign style, powerful anti-racism message demonstrating human equality, professional photography quality, photorealistic detail."""
                
                response = self.client.images.generate(
                    prompt=combination_prompt,
                    **self.image_settings
                )
                
                combo_url = response.data[0].url
                combo_response = requests.get(combo_url)
                combo_response.raise_for_status()
                
                combo_path = session_dir / "campaigns" / f"campaign_{i}.png"
                combo_path.parent.mkdir(exist_ok=True)
                
                with open(combo_path, 'wb') as f:
                    f.write(combo_response.content)
                
                combinations.append({
                    "combination": i,
                    "based_on_variation": variation['variation'],
                    "image_path": str(combo_path),
                    "image_url": combo_url,
                    "prompt": combination_prompt
                })
                
                print(f"✅ Campaign combination {i} completed")
                
            except Exception as e:
                print(f"❌ Combination {i} failed: {e}")
                combinations.append({
                    "combination": i,
                    "error": str(e)
                })
        
        return combinations
    
    def generate_quick_test_campaign(self) -> str:
        """Generate quick test campaign."""
        
        print("🎯 Quick Test Campaign v5.0")
        print("=" * 50)
        print("Strategy: Optimized feature-based prompts")
        
        # Create session
        session_id = str(uuid.uuid4())[:8]
        session_dir = self.base_output_dir / f"quick-test-{session_id}"
        session_dir.mkdir(parents=True, exist_ok=True)
        (session_dir / "optimized").mkdir(exist_ok=True)
        (session_dir / "skeleton").mkdir(exist_ok=True)
        (session_dir / "campaigns").mkdir(exist_ok=True)
        (session_dir / "metadata").mkdir(exist_ok=True)
        
        print(f"📁 Session: {session_dir}")
        
        # Step 1: Generate optimized variations
        print(f"\n🎨 Step 1: Generating optimized face variations")
        variations = self.generate_optimized_variations(session_dir)
        
        # Step 2: Generate skeleton
        print(f"\n💀 Step 2: Generating skeleton")
        skeleton_path = self.generate_skeleton(session_dir)
        
        # Step 3: Create campaign combinations
        print(f"\n🎨 Step 3: Creating campaign combinations")
        combinations = self.create_campaign_combinations(variations, session_dir)
        
        # Save results
        results = {
            "session_id": f"quick-test-{session_id}",
            "approach": "v5.0_optimized_features",
            "variations": variations,
            "skeleton_path": skeleton_path,
            "combinations": combinations,
            "generated_at": datetime.now().isoformat()
        }
        
        metadata_path = session_dir / "metadata" / "quick_test_results.json"
        with open(metadata_path, 'w') as f:
            json.dump(results, f, indent=2)
        
        # Create assessment guide
        self.create_assessment_guide(session_dir, results, session_id)
        
        successful_variations = len([v for v in variations if v.get('image_path')])
        successful_combinations = len([c for c in combinations if c.get('image_path')])
        
        print(f"\n🎉 Quick test generation completed!")
        print(f"✅ Generated {successful_variations}/5 optimized variations")
        print(f"✅ Generated {successful_combinations} campaign combinations")
        print(f"📸 Review for resemblance assessment")
        print(f"📁 Location: {session_dir}")
        
        return str(session_dir)
    
    def create_assessment_guide(self, session_dir: Path, results: dict, session_id: str):
        """Create resemblance assessment guide."""
        
        guide_path = session_dir / "ASSESSMENT_GUIDE.md"
        with open(guide_path, 'w') as f:
            f.write(f"""# Quick Test Campaign v5.0 - Assessment Guide
## Session: quick-test-{session_id}

### "Beneath the Surface" Anti-Racism Campaign
**Approach**: Optimized feature-based generation  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

### Resemblance Assessment Process

#### Step 1: Face Variation Review
1. Open `/optimized/` folder
2. Compare each `optimized_X_face.png` with your appearance
3. Rate resemblance for each (1-10 scale):
   - 1-3: Not recognizable as you
   - 4-6: Some resemblance but not convincing
   - 7-8: Good resemblance, recognizable
   - 9-10: "That's definitely me!"

#### Step 2: Campaign Combination Review  
1. Open `/campaigns/` folder
2. Evaluate each `campaign_X.png`:
   - Left half: Does it look like you?
   - Right half: Clear skeleton structure?
   - Split: Clean vertical division?
   - Message: Powerful "same foundation" impact?

#### Step 3: Select Best Result
- Choose highest-rated resemblance
- Verify campaign message effectiveness
- Consider social sharing readiness

### Results Summary
""")
            
            for variation in results.get('variations', []):
                status = "✅ SUCCESS" if variation.get('image_path') else "❌ FAILED"
                f.write(f"- **Optimized Variation {variation['variation']}**: {status}\n")
            
            f.write(f"\n### Campaign Combinations\n")
            
            for combination in results.get('combinations', []):
                status = "✅ SUCCESS" if combination.get('image_path') else "❌ FAILED"
                f.write(f"- **Campaign {combination.get('combination', 'N/A')}**: {status}\n")
            
            f.write(f"""
### Success Criteria
- [ ] At least one variation rated 7+ for resemblance
- [ ] Campaign message clearly demonstrates equality
- [ ] Image quality suitable for social sharing
- [ ] "Different faces, same foundation" impact achieved

### Next Steps Based on Results

#### If High Resemblance Achieved (7-10 rating):
✅ **Success!** Proceed with:
- Web interface development
- Social media integration
- Campaign launch preparation

#### If Moderate Resemblance (4-6 rating):
🔄 **Iterate with**:
- Refined feature descriptions
- Different lighting styles
- Additional prompt variations

#### If Low Resemblance (1-3 rating):
🎯 **Strategy Change**:
- Manual detailed description input
- Different AI model approaches
- Professional photo editing consideration

### Campaign Impact Assessment
Once resemblance is satisfactory, evaluate:
- Does the image make you think "that's me showing our shared humanity"?
- Would this be powerful to share on social media?
- Does it effectively communicate the anti-racism message?
- Is the "beneath the surface we're all the same" clear?

---
**Goal Achievement**: When you look at a campaign image and think "that's definitely me, and this shows we're all human underneath," we've succeeded in creating a personally powerful anti-racism tool.
""")


def main():
    """Run quick test generation."""
    
    generator = QuickTestGenerator()
    session_dir = generator.generate_quick_test_campaign()
    
    print(f"\n🎯 Quick test v5.0 complete!")
    print(f"💡 Review optimized variations for best resemblance")
    print(f"📊 Use assessment guide to rate results")
    print(f"📁 Results: {session_dir}")
    
    return 0

if __name__ == "__main__":
    exit(main())
