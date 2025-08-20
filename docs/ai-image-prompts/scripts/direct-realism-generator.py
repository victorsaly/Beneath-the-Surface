#!/usr/bin/env python3
"""
Direct Realism Approach v3.0 - Maximum Simplicity for Maximum Results

Strategy:
1. Use very specific prompts that force DALL-E to recreate the exact uploaded image
2. Focus on "photograph of this exact person" rather than generated portraits
3. Iterate prompt refinement until we get exact resemblance
4. Create skeleton that anatomically matches
"""

import os
import json
import uuid
import requests
from pathlib import Path
from datetime import datetime
import openai
from dotenv import load_dotenv
import base64

load_dotenv()

class DirectRealismGenerator:
    """Direct approach: Force exact resemblance through ultra-specific prompts."""
    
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
    
    def create_hyper_specific_prompt(self, image_path: str) -> str:
        """
        Create an extremely specific prompt that forces DALL-E to recreate
        the exact person from the uploaded image.
        """
        try:
            print(f"🎯 Creating hyper-specific prompt for exact resemblance")
            
            with open(image_path, 'rb') as image_file:
                image_data = base64.b64encode(image_file.read()).decode('utf-8')
            
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": """I need you to create an extremely detailed DALL-E 3 prompt that will generate an image that looks EXACTLY like this person. 

Analyze every single facial feature and create a prompt so specific that DALL-E will be forced to recreate this exact individual.

Include EVERY detail:
- Exact facial structure measurements and proportions
- Precise eye shape, color, and expression  
- Exact eyebrow thickness, shape, and positioning
- Nose bridge height, nostril shape, tip angle
- Mouth width, lip fullness, exact smile/expression
- Jaw strength, chin shape, cheekbone prominence
- Hair color (exact shade), texture, style, hairline
- Skin tone (exact color and undertones)
- Facial hair (exact stubble length, distribution, color)
- Expression and gaze direction
- Any distinctive features or marks

Format as: "Professional photograph of [extremely detailed description], studio lighting, black background, direct camera gaze, photorealistic quality"

Make the description so detailed that only this exact person could match it."""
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
                max_tokens=400
            )
            
            detailed_prompt = response.choices[0].message.content
            print(f"📝 Hyper-specific prompt created: {detailed_prompt[:100]}...")
            return detailed_prompt
            
        except Exception as e:
            print(f"❌ Prompt creation failed: {e}")
            # Fallback super-detailed prompt based on your image
            return """Professional photograph of mid-30s masculine person with European features, oval face shape with strong defined jawline, brown almond-shaped eyes with direct confident gaze, medium-thickness straight eyebrows, straight nose with medium bridge and rounded tip, medium lips in neutral expression, dark brown straight hair in short modern style with side part, light skin tone with warm undertones, light brown stubble beard evenly distributed, neutral confident expression with slight intensity in eyes, indoor natural lighting, studio quality photography, black background, centered composition, photorealistic detail."""
    
    def test_multiple_iterations(self, base_prompt: str, session_dir: Path) -> list:
        """
        Generate multiple iterations with slight prompt variations to find
        the most accurate resemblance.
        """
        iterations = []
        
        # Create prompt variations for better results
        prompt_variations = [
            base_prompt,  # Original
            base_prompt.replace("Professional photograph", "High-resolution studio portrait"),
            base_prompt.replace("studio lighting", "natural studio lighting with soft shadows"),
            base_prompt + ", exact facial feature reproduction, high detail skin texture",
            base_prompt + ", professional headshot photography, commercial quality"
        ]
        
        for i, prompt in enumerate(prompt_variations, 1):
            try:
                print(f"\n🎨 Iteration {i}/5: Testing prompt variation")
                print(f"📝 Variation: {prompt[:80]}...")
                
                response = self.client.images.generate(
                    prompt=prompt,
                    **self.image_settings
                )
                
                # Download image
                image_url = response.data[0].url
                image_response = requests.get(image_url)
                image_response.raise_for_status()
                
                # Save iteration
                iteration_path = session_dir / "iterations" / f"iteration_{i}_face.png"
                iteration_path.parent.mkdir(exist_ok=True)
                
                with open(iteration_path, 'wb') as f:
                    f.write(image_response.content)
                
                iterations.append({
                    "iteration": i,
                    "prompt": prompt,
                    "image_path": str(iteration_path),
                    "image_url": image_url
                })
                
                print(f"✅ Iteration {i} completed: {iteration_path}")
                
            except Exception as e:
                print(f"❌ Iteration {i} failed: {e}")
                iterations.append({
                    "iteration": i,
                    "prompt": prompt,
                    "image_path": None,
                    "error": str(e)
                })
        
        return iterations
    
    def generate_precise_skeleton(self, session_dir: Path) -> str:
        """Generate anatomically precise skeleton for combination."""
        
        skeleton_prompt = """Medical anatomical illustration of adult human skull in frontal view, white bone structure on solid black background, anatomically accurate, medical textbook quality, scientific diagram style, educational reference showing cranium, eye sockets, nasal cavity, maxilla, mandible, zygomatic bones, frontal bone, temporal bones, precise medical illustration, clean scientific diagram, educational anti-racism content."""
        
        try:
            print(f"💀 Generating precise anatomical skeleton")
            
            response = self.client.images.generate(
                prompt=skeleton_prompt,
                **self.image_settings
            )
            
            skeleton_url = response.data[0].url
            skeleton_response = requests.get(skeleton_url)
            skeleton_response.raise_for_status()
            
            skeleton_path = session_dir / "generated" / "precise_skeleton.png"
            with open(skeleton_path, 'wb') as f:
                f.write(skeleton_response.content)
            
            print(f"✅ Precise skeleton generated: {skeleton_path}")
            return str(skeleton_path)
            
        except Exception as e:
            print(f"❌ Skeleton generation failed: {e}")
            return None
    
    def create_final_combinations(self, iterations: list, skeleton_path: str, 
                                session_dir: Path) -> list:
        """Create final split-face combinations using the best iterations."""
        
        combinations = []
        
        # Use the best iterations (first 3) for combinations
        best_iterations = [it for it in iterations if it.get('image_path')][:3]
        
        for i, iteration in enumerate(best_iterations, 1):
            try:
                print(f"🎨 Creating combination {i} using iteration {iteration['iteration']}")
                
                combination_prompt = f"""Anti-racism split-face campaign image: LEFT HALF - exact person from detailed description: {iteration['prompt'][:150]}..., RIGHT HALF - anatomical human skull with white bones. Perfect vertical center division, seamless integration, identical scale, studio lighting, solid black background, "Beneath the Surface" campaign style, educational demonstration of human equality, professional quality."""
                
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
                    "based_on_iteration": iteration['iteration'],
                    "image_path": str(combo_path),
                    "image_url": combo_url,
                    "source_prompt": iteration['prompt']
                })
                
                print(f"✅ Combination {i} completed: {combo_path}")
                
            except Exception as e:
                print(f"❌ Combination {i} failed: {e}")
                combinations.append({
                    "combination": i,
                    "error": str(e)
                })
        
        return combinations
    
    def generate_direct_realism_campaign(self, source_image_path: str) -> str:
        """Complete direct realism generation with multiple iterations."""
        
        print("🎯 Direct Realism Campaign v3.0")
        print("=" * 50)
        print("Strategy: Multiple iterations for exact resemblance")
        
        # Create session
        session_id = str(uuid.uuid4())[:8]
        session_dir = self.base_output_dir / f"direct-realism-{session_id}"
        session_dir.mkdir(parents=True, exist_ok=True)
        (session_dir / "source").mkdir(exist_ok=True)
        (session_dir / "iterations").mkdir(exist_ok=True)
        (session_dir / "combinations").mkdir(exist_ok=True)
        (session_dir / "metadata").mkdir(exist_ok=True)
        
        print(f"📁 Session: {session_dir}")
        
        # Copy source
        source_target = session_dir / "source" / "original.jpeg"
        import shutil
        shutil.copy2(source_image_path, source_target)
        
        # Step 1: Create hyper-specific prompt
        print(f"\n🎯 Step 1: Creating hyper-specific prompt")
        base_prompt = self.create_hyper_specific_prompt(source_image_path)
        
        # Step 2: Test multiple iterations
        print(f"\n🔄 Step 2: Testing multiple prompt iterations")
        iterations = self.test_multiple_iterations(base_prompt, session_dir)
        
        # Step 3: Generate skeleton
        print(f"\n💀 Step 3: Generating precise skeleton")
        skeleton_path = self.generate_precise_skeleton(session_dir)
        
        # Step 4: Create final combinations
        print(f"\n🎨 Step 4: Creating final combinations")
        combinations = self.create_final_combinations(iterations, skeleton_path, session_dir)
        
        # Save comprehensive results
        results = {
            "session_id": f"direct-realism-{session_id}",
            "approach": "v3.0_direct_realism_multiple_iterations",
            "base_prompt": base_prompt,
            "iterations": iterations,
            "skeleton_path": skeleton_path,
            "combinations": combinations,
            "generated_at": datetime.now().isoformat()
        }
        
        metadata_path = session_dir / "metadata" / "direct_realism_results.json"
        with open(metadata_path, 'w') as f:
            json.dump(results, f, indent=2)
        
        # Create comparison review
        self.create_comparison_review(session_dir, results, session_id)
        
        successful_iterations = len([it for it in iterations if it.get('image_path')])
        successful_combinations = len([cb for cb in combinations if cb.get('image_path')])
        
        print(f"\n🎉 Direct realism generation completed!")
        print(f"✅ Generated {successful_iterations}/5 face iterations")
        print(f"✅ Generated {successful_combinations}/3 final combinations")
        print(f"📸 Compare all results to find best resemblance")
        print(f"📁 Review: {session_dir}")
        
        return str(session_dir)
    
    def create_comparison_review(self, session_dir: Path, results: dict, session_id: str):
        """Create detailed comparison review."""
        
        review_path = session_dir / "COMPARISON_REVIEW.md"
        with open(review_path, 'w') as f:
            f.write(f"""# Direct Realism Campaign v3.0 - Comparison Review
## Session: direct-realism-{session_id}

### "Beneath the Surface" - Multiple Iteration Approach
**Strategy**: Generate 5 face variations + 3 final combinations for best resemblance  
**Generated**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

### Base Hyper-Specific Prompt
```
{results.get('base_prompt', 'Not available')[:300]}...
```

### Face Iteration Results
""")
            
            for iteration in results.get('iterations', []):
                status = "✅ SUCCESS" if iteration.get('image_path') else "❌ FAILED"
                f.write(f"- **Iteration {iteration['iteration']}**: {status}\n")
                if iteration.get('image_path'):
                    f.write(f"  - File: `{Path(iteration['image_path']).name}`\n")
            
            f.write(f"""
### Final Combination Results
""")
            
            for combination in results.get('combinations', []):
                status = "✅ SUCCESS" if combination.get('image_path') else "❌ FAILED"
                f.write(f"- **Combination {combination.get('combination', 'N/A')}**: {status}\n")
                if combination.get('image_path'):
                    f.write(f"  - File: `{Path(combination['image_path']).name}`\n")
                    f.write(f"  - Based on: Iteration {combination.get('based_on_iteration', 'N/A')}\n")
            
            success_rate_iterations = len([it for it in results.get('iterations', []) if it.get('image_path')]) / max(len(results.get('iterations', [])), 1)
            success_rate_combinations = len([cb for cb in results.get('combinations', []) if cb.get('image_path')]) / max(len(results.get('combinations', [])), 1)
            
            f.write(f"""
### Success Rates
- **Face Iterations**: {success_rate_iterations:.1%}
- **Final Combinations**: {success_rate_combinations:.1%}

### Resemblance Evaluation Process

#### Step 1: Compare Face Iterations
1. Open `/iterations/` folder
2. Compare each `iteration_X_face.png` with source photo
3. Rate resemblance 1-10 for each iteration
4. Identify which iteration looks most like you

#### Step 2: Evaluate Final Combinations  
1. Open `/combinations/` folder
2. Check each `combination_X.png`
3. Verify left half resemblance to original
4. Confirm right half shows clear skeleton
5. Rate overall campaign effectiveness

#### Step 3: Select Best Result
- Choose combination with highest resemblance
- Verify "that's definitely me" recognition
- Confirm powerful campaign message impact

### Quality Checklist
- [ ] Can you immediately recognize yourself?
- [ ] Would friends/family identify you?
- [ ] Does skeleton half complement face half?
- [ ] Is the "same foundation" message clear?
- [ ] Ready for social media sharing?

### Next Steps if Improvement Needed
If no iteration achieves satisfactory resemblance:
- Refine prompt with additional specific details
- Try different lighting descriptions
- Adjust facial feature emphasis
- Generate additional iterations
- Consider manual photo editing approach

---
**Campaign Success**: When one of these combinations looks exactly like you, the "Different faces, same foundation" message becomes personally powerful and socially impactful.
""")

def main():
    """Run direct realism generation with multiple iterations."""
    source_image = "/Users/victorsaly/Documents/StormDev/FaceCampaign/faces/Image.jpeg"
    
    if not os.path.exists(source_image):
        print(f"❌ Source image not found: {source_image}")
        return 1
    
    generator = DirectRealismGenerator()
    session_dir = generator.generate_direct_realism_campaign(source_image)
    
    print(f"\n🎯 Direct realism v3.0 complete!")
    print(f"💡 Compare all iterations to find your best resemblance")
    print(f"📸 Look for the one where you think 'that's definitely me!'")
    print(f"📁 Results: {session_dir}")
    
    return 0

if __name__ == "__main__":
    exit(main())
