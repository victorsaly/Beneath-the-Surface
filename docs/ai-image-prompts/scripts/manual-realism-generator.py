#!/usr/bin/env python3
"""
Manual Realism Generator v4.0 - User-Directed Realism

Strategy:
1. User provides detailed description of themselves
2. Generate multiple variations based on that description
3. Find the best resemblance through iteration
4. Create final combinations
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

class ManualRealismGenerator:
    """User-directed realism: Generate from detailed self-description."""
    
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
    
    def generate_face_variations(self, description: str, session_dir: Path) -> list:
        """Generate multiple face variations from description."""
        
        variations = []
        
        # Create different prompt styles for the same description
        prompt_styles = [
            f"Professional studio portrait photograph of {description}, soft natural lighting, solid black background, direct confident gaze, professional headshot, high resolution, photorealistic",
            
            f"High-definition photograph of {description}, commercial photography studio lighting, black backdrop, centered composition, professional portrait style, sharp focus, detailed facial features",
            
            f"Professional headshot of {description}, clean studio lighting, black background, business portrait style, confident expression, high-end photography, commercial quality",
            
            f"Portrait photograph of {description}, professional studio setup, black seamless background, natural lighting, editorial style photography, sharp detail, professional quality",
            
            f"Commercial portrait of {description}, professional photography lighting, solid black background, business headshot style, confident demeanor, high resolution photography"
        ]
        
        for i, prompt in enumerate(prompt_styles, 1):
            try:
                print(f"🎨 Generating variation {i}/5")
                print(f"📝 Style: {prompt[:60]}...")
                
                response = self.client.images.generate(
                    prompt=prompt,
                    **self.image_settings
                )
                
                # Download image
                image_url = response.data[0].url
                image_response = requests.get(image_url)
                image_response.raise_for_status()
                
                # Save variation
                variation_path = session_dir / "variations" / f"variation_{i}_face.png"
                variation_path.parent.mkdir(exist_ok=True)
                
                with open(variation_path, 'wb') as f:
                    f.write(image_response.content)
                
                variations.append({
                    "variation": i,
                    "prompt": prompt,
                    "image_path": str(variation_path),
                    "image_url": image_url
                })
                
                print(f"✅ Variation {i} completed: {variation_path}")
                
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
        
        skeleton_prompt = """Medical anatomical illustration of adult human skull in frontal view, white bone structure on solid black background, anatomically accurate, medical textbook quality, scientific diagram style, educational reference showing cranium, eye sockets, nasal cavity, maxilla, mandible, zygomatic bones, frontal bone, temporal bones, precise medical illustration, clean scientific diagram."""
        
        try:
            print(f"💀 Generating anatomical skeleton")
            
            response = self.client.images.generate(
                prompt=skeleton_prompt,
                **self.image_settings
            )
            
            skeleton_url = response.data[0].url
            skeleton_response = requests.get(skeleton_url)
            skeleton_response.raise_for_status()
            
            skeleton_path = session_dir / "skeleton" / "medical_skeleton.png"
            skeleton_path.parent.mkdir(exist_ok=True)
            
            with open(skeleton_path, 'wb') as f:
                f.write(skeleton_response.content)
            
            print(f"✅ Skeleton generated: {skeleton_path}")
            return str(skeleton_path)
            
        except Exception as e:
            print(f"❌ Skeleton generation failed: {e}")
            return None
    
    def create_combinations(self, variations: list, description: str, session_dir: Path) -> list:
        """Create split-face combinations."""
        
        combinations = []
        
        # Use successful variations for combinations
        successful_variations = [v for v in variations if v.get('image_path')][:3]
        
        for i, variation in enumerate(successful_variations, 1):
            try:
                print(f"🎨 Creating combination {i} from variation {variation['variation']}")
                
                # Extract key features from description for consistency
                combination_prompt = f"""Anti-racism campaign split-face image: LEFT HALF - professional portrait of {description}, RIGHT HALF - anatomical human skull with white bones. Perfect vertical center division at nose bridge, seamless split, identical scale and positioning, both halves professionally lit, solid black background, "Beneath the Surface" campaign style, powerful anti-racism message, photorealistic quality, professional photography standard."""
                
                response = self.client.images.generate(
                    prompt=combination_prompt,
                    **self.image_settings
                )
                
                combo_url = response.data[0].url
                combo_response = requests.get(combo_url)
                combo_response.raise_for_status()
                
                combo_path = session_dir / "combinations" / f"combination_{i}.png"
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
                
                print(f"✅ Combination {i} completed: {combo_path}")
                
            except Exception as e:
                print(f"❌ Combination {i} failed: {e}")
                combinations.append({
                    "combination": i,
                    "error": str(e)
                })
        
        return combinations
    
    def generate_manual_realism_campaign(self, description: str) -> str:
        """Complete manual realism generation."""
        
        print("🎯 Manual Realism Campaign v4.0")
        print("=" * 50)
        print("Strategy: User-directed detailed description")
        print(f"📝 Description: {description[:80]}...")
        
        # Create session
        session_id = str(uuid.uuid4())[:8]
        session_dir = self.base_output_dir / f"manual-realism-{session_id}"
        session_dir.mkdir(parents=True, exist_ok=True)
        (session_dir / "variations").mkdir(exist_ok=True)
        (session_dir / "skeleton").mkdir(exist_ok=True)
        (session_dir / "combinations").mkdir(exist_ok=True)
        (session_dir / "metadata").mkdir(exist_ok=True)
        
        print(f"📁 Session: {session_dir}")
        
        # Step 1: Generate face variations
        print(f"\n🎨 Step 1: Generating face variations")
        variations = self.generate_face_variations(description, session_dir)
        
        # Step 2: Generate skeleton
        print(f"\n💀 Step 2: Generating skeleton")
        skeleton_path = self.generate_skeleton(session_dir)
        
        # Step 3: Create combinations
        print(f"\n🎨 Step 3: Creating final combinations")
        combinations = self.create_combinations(variations, description, session_dir)
        
        # Save results
        results = {
            "session_id": f"manual-realism-{session_id}",
            "approach": "v4.0_manual_description_realism",
            "description": description,
            "variations": variations,
            "skeleton_path": skeleton_path,
            "combinations": combinations,
            "generated_at": datetime.now().isoformat()
        }
        
        metadata_path = session_dir / "metadata" / "manual_realism_results.json"
        with open(metadata_path, 'w') as f:
            json.dump(results, f, indent=2)
        
        # Create review
        self.create_review(session_dir, results, session_id)
        
        successful_variations = len([v for v in variations if v.get('image_path')])
        successful_combinations = len([c for c in combinations if c.get('image_path')])
        
        print(f"\n🎉 Manual realism generation completed!")
        print(f"✅ Generated {successful_variations}/5 face variations")
        print(f"✅ Generated {successful_combinations} final combinations")
        print(f"📸 Review results for best resemblance")
        print(f"📁 Location: {session_dir}")
        
        return str(session_dir)
    
    def create_review(self, session_dir: Path, results: dict, session_id: str):
        """Create review document."""
        
        review_path = session_dir / "REVIEW.md"
        with open(review_path, 'w') as f:
            f.write(f"""# Manual Realism Campaign v4.0 - Review
## Session: manual-realism-{session_id}

### Description Used
```
{results.get('description', 'Not available')}
```

### Variations Generated
""")
            
            for variation in results.get('variations', []):
                status = "✅ SUCCESS" if variation.get('image_path') else "❌ FAILED"
                f.write(f"- **Variation {variation['variation']}**: {status}\n")
                if variation.get('image_path'):
                    f.write(f"  - File: `{Path(variation['image_path']).name}`\n")
            
            f.write(f"""
### Final Combinations
""")
            
            for combination in results.get('combinations', []):
                status = "✅ SUCCESS" if combination.get('image_path') else "❌ FAILED"
                f.write(f"- **Combination {combination.get('combination', 'N/A')}**: {status}\n")
                if combination.get('image_path'):
                    f.write(f"  - File: `{Path(combination['image_path']).name}`\n")
            
            f.write(f"""
### Resemblance Assessment
1. Compare each variation with your actual appearance
2. Rate resemblance 1-10 for each
3. Select best variation for future iterations
4. Evaluate final combinations for campaign effectiveness

### Next Steps for Improvement
- Refine description with more specific details
- Adjust lighting/style preferences  
- Generate additional variations
- Test different prompt approaches
""")


def get_user_description():
    """Get detailed description from user."""
    
    print("\n📝 Please provide a detailed description of yourself:")
    print("Include: age range, facial structure, eye color/shape, hair, skin tone, etc.")
    print("Example: 'mid-30s man with oval face, brown eyes, dark hair, light skin, slight stubble'")
    print("\nYour description:")
    
    return input("> ").strip()


def main():
    """Run manual realism generation."""
    
    # Get description from user
    description = get_user_description()
    
    if not description:
        print("❌ Description required")
        return 1
    
    print(f"\n🎯 Generating campaign images based on:")
    print(f"📝 \"{description}\"")
    
    generator = ManualRealismGenerator()
    session_dir = generator.generate_manual_realism_campaign(description)
    
    print(f"\n🎯 Manual realism v4.0 complete!")
    print(f"💡 Compare variations to find best resemblance")
    print(f"📸 Look for 'that looks like me!' moment")
    print(f"📁 Results: {session_dir}")
    
    return 0

if __name__ == "__main__":
    exit(main())
