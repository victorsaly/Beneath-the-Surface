#!/usr/bin/env python3
"""
🔬 Advanced Realistic Face Models
Find the best models for ultra-realistic face-to-skeleton transformation
Using /faces/Image.jpeg as base for perfect compositing
"""

import os
import sys
import time
import json
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageEnhance
except ImportError:
    print("❌ Missing packages. Installing...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow"])
    import replicate
    import requests
    from PIL import Image, ImageEnhance

class AdvancedRealisticModels:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.base_image = "../assets/faces/Image.jpeg"
        self.output_dir = Path("../outputs/archives/\1")
        self.output_dir.mkdir(exist_ok=True)
        
        # Advanced models for ultra-realistic face transformation
        self.advanced_models = {
            "flux_dev_realistic": {
                "id": "black-forest-labs/flux-dev",
                "description": "FLUX.1 Dev - Most advanced realistic model",
                "strength_range": (0.15, 0.35),
                "best_for": "Photorealistic face preservation with perfect anatomical overlay",
                "cost": "$0.003 per image"
            },
            
            "sdxl_realistic": {
                "id": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                "description": "SDXL with realistic presets",
                "strength_range": (0.2, 0.4),
                "best_for": "High quality realistic transformations",
                "cost": "$0.0023 per image"
            },
            
            "realistic_vision": {
                "id": "lucataco/realistic-vision-v5.1:69929b44-c2ad-4e85-b7cd-1dce7b3d93b9",
                "description": "Realistic Vision v5.1 - Specialized for realistic faces",
                "strength_range": (0.25, 0.45),
                "best_for": "Ultra-realistic face details with artistic overlay",
                "cost": "$0.004 per image"
            },
            
            "juggernaut_realistic": {
                "id": "lucataco/juggernaut-xl-v9:bea09cf018e513cef0841719559ea86e5451d3b5dda85001dd5c16bbadd61ccf",
                "description": "Juggernaut XL v9 - Professional realistic model",
                "strength_range": (0.2, 0.4),
                "best_for": "Professional photography quality with medical overlay",
                "cost": "$0.005 per image"
            },
            
            "epicrealism": {
                "id": "dev-1-2-0/epicrealism-xl:1cf9b20f6b1d3a35b8b9688f7dc34a00a2cad5e2b1e1d83b095ce95c6e79e52e",
                "description": "EpicRealism XL - Specialized for realistic portraits",
                "strength_range": (0.3, 0.5),
                "best_for": "Artistic realistic portraits with anatomical elements",
                "cost": "$0.006 per image"
            }
        }
    
    def get_perfect_prompts_for_face_skeleton(self):
        """Optimized prompts for perfect face-skeleton compositing"""
        return {
            "medical_precision": {
                "positive": """
                ultra-realistic professional medical visualization, half human face half transparent anatomical skull,
                photorealistic facial features perfectly preserved, ghosted cranial bone structure overlay,
                medical imaging quality, scientific illustration precision, clean studio lighting,
                anatomical transparency effect, educational medical content, front-facing portrait,
                skin texture detail, natural facial expression, clinical photography quality,
                precise anatomical accuracy, transparent bone visualization through skin
                """,
                "negative": """
                cartoon, anime, artistic interpretation, horror, gore, scary, dark lighting,
                distorted face, unrealistic proportions, low quality, blurry, amateur photography,
                fantasy elements, supernatural, dramatic shadows, stylized art
                """,
                "strength": 0.25,  # Low strength = better face preservation
                "guidance": 8.0,
                "steps": 50
            },
            
            "photorealistic_composite": {
                "positive": """
                hyper-realistic portrait photography, seamless half-face half-skull composition,
                perfect facial feature preservation, transparent anatomical overlay, 
                professional studio quality, medical visualization aesthetic, clean background,
                realistic skin texture, natural lighting, precise bone structure detail,
                scientific accuracy, educational medical illustration, photographic realism,
                anatomical transparency, perfect symmetry, high resolution detail
                """,
                "negative": """
                artistic style, cartoon, anime, horror elements, gore, scary atmosphere,
                distorted anatomy, unrealistic face, low quality, blurry details,
                dark mood, supernatural effects, fantasy elements, amateur quality
                """,
                "strength": 0.2,   # Maximum face preservation
                "guidance": 9.0,
                "steps": 60
            },
            
            "clinical_accuracy": {
                "positive": """
                clinical medical photography, precise anatomical visualization, realistic human face with transparent skull overlay,
                medical imaging quality, diagnostic visualization, professional healthcare presentation,
                accurate bone structure, preserved facial identity, educational medical content,
                clean clinical lighting, scientific precision, anatomical transparency effect,
                hospital-grade imaging quality, medical illustration accuracy
                """,
                "negative": """
                artistic interpretation, stylized, horror, scary, gore, unrealistic anatomy,
                cartoonish, low quality medical imagery, inaccurate anatomy, dark lighting,
                amateur photography, fantasy elements, distorted proportions
                """,
                "strength": 0.15,  # Minimal transformation for maximum realism
                "guidance": 7.5,
                "steps": 45
            }
        }
    
    def test_model_with_your_face(self, model_key, prompt_style="medical_precision"):
        """Test specific model with your face image"""
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        if not os.path.exists(self.base_image):
            print(f"❌ Base image not found: {self.base_image}")
            return None
        
        model_info = self.advanced_models[model_key]
        prompts = self.get_perfect_prompts_for_face_skeleton()
        prompt_config = prompts[prompt_style]
        
        print(f"🧬 Testing {model_info['description']}")
        print(f"💰 Cost: {model_info['cost']}")
        print(f"🎯 Strength: {prompt_config['strength']} (face preservation)")
        print(f"📸 Using: {self.base_image}")
        
        try:
            with open(self.base_image, "rb") as image_file:
                print("🚀 Submitting to Replicate...")
                
                output = replicate.run(
                    model_info["id"],
                    input={
                        "image": image_file,
                        "prompt": prompt_config["positive"],
                        "negative_prompt": prompt_config["negative"],
                        "num_inference_steps": prompt_config["steps"],
                        "guidance_scale": prompt_config["guidance"],
                        "strength": prompt_config["strength"],
                        "width": 768,
                        "height": 768,
                        "scheduler": "K_EULER_ANCESTRAL"
                    }
                )
            
            if output:
                result_url = output[0] if isinstance(output, list) else output
                print(f"✅ Generation successful!")
                print(f"🔗 Result URL: {result_url}")
                
                # Download and save
                response = requests.get(result_url)
                if response.status_code == 200:
                    filename = f"your_face_{model_key}_{prompt_style}_realistic.png"
                    output_path = self.output_dir / filename
                    
                    with open(output_path, "wb") as f:
                        f.write(response.content)
                    
                    print(f"📁 Saved: {output_path}")
                    
                    # Create side-by-side comparison
                    self.create_comparison_image(output_path, model_key, prompt_style)
                    
                    return output_path
                else:
                    print(f"❌ Download failed: {response.status_code}")
                    return None
            else:
                print("❌ No output received")
                return None
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def create_comparison_image(self, result_path, model_key, prompt_style):
        """Create side-by-side comparison with original"""
        
        try:
            # Load original and result
            original = Image.open(self.base_image)
            result = Image.open(result_path)
            
            # Resize to same height
            target_height = 512
            original = original.resize((int(original.width * target_height / original.height), target_height))
            result = result.resize((int(result.width * target_height / result.height), target_height))
            
            # Create comparison
            comparison_width = original.width + result.width + 20
            comparison = Image.new('RGB', (comparison_width, target_height + 100), (240, 240, 240))
            
            # Paste images
            comparison.paste(original, (0, 50))
            comparison.paste(result, (original.width + 20, 50))
            
            # Add labels
            from PIL import ImageDraw, ImageFont
            draw = ImageDraw.Draw(comparison)
            
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                small_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
            except:
                font = ImageFont.load_default()
                small_font = ImageFont.load_default()
            
            # Labels
            draw.text((original.width//2, 10), "ORIGINAL", anchor="mm", fill=(60, 60, 60), font=font)
            draw.text((original.width + 10 + result.width//2, 10), "AI REALISTIC SKULL", anchor="mm", fill=(60, 60, 60), font=font)
            
            # Model info
            model_info = self.advanced_models[model_key]
            draw.text((comparison_width//2, target_height + 60), f"Model: {model_info['description']}", 
                     anchor="mm", fill=(100, 100, 100), font=small_font)
            draw.text((comparison_width//2, target_height + 80), f"Style: {prompt_style} | Cost: {model_info['cost']}", 
                     anchor="mm", fill=(120, 120, 120), font=small_font)
            
            # Save comparison
            comparison_path = self.output_dir / f"comparison_{model_key}_{prompt_style}.png"
            comparison.save(comparison_path, "PNG")
            
            print(f"📊 Comparison saved: {comparison_path}")
            
        except Exception as e:
            print(f"⚠️  Comparison creation failed: {e}")
    
    def test_best_models_for_your_face(self):
        """Test the top 3 models with your face"""
        
        print("🧬" + "="*60 + "🧬")
        print("🔬    TESTING BEST REALISTIC MODELS WITH YOUR FACE    🔬")
        print("📸    Using: /faces/Image.jpeg                        📸")
        print("🎯    Goal: Perfect face-skeleton composite           🎯")
        print("🧬" + "="*60 + "🧬")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            print("🔑 Get token: https://replicate.com/account/api-tokens")
            print("📝 Set: export REPLICATE_API_TOKEN='your-token'")
            return
        
        # Test top 3 models in order of quality
        top_models = [
            ("flux_dev_realistic", "medical_precision"),
            ("sdxl_realistic", "photorealistic_composite"), 
            ("realistic_vision", "clinical_accuracy")
        ]
        
        results = []
        total_cost = 0
        
        for i, (model_key, prompt_style) in enumerate(top_models, 1):
            print(f"\n🧪 TEST {i}/3: {model_key.upper()}")
            print("-" * 50)
            
            result = self.test_model_with_your_face(model_key, prompt_style)
            if result:
                results.append((model_key, prompt_style, result))
                model_cost = float(self.advanced_models[model_key]["cost"].replace("$", "").replace(" per image", ""))
                total_cost += model_cost
                print(f"✅ SUCCESS! Quality result saved.")
            else:
                print(f"❌ Failed.")
            
            # Rate limiting
            if i < len(top_models):
                print("⏱️  Waiting 3 seconds...")
                time.sleep(3)
        
        # Summary
        print(f"\n🎊 TESTING COMPLETE!")
        print(f"📊 Successful results: {len(results)}/3")
        print(f"💰 Total cost: ${total_cost:.4f}")
        print(f"📁 All results in: {self.output_dir}/")
        
        if results:
            print(f"\n🏆 BEST RESULTS:")
            for i, (model, style, path) in enumerate(results, 1):
                model_info = self.advanced_models[model]
                print(f"  {i}. {model_info['description']}")
                print(f"     File: {path.name}")
                print(f"     Quality: {model_info['best_for']}")
                print(f"     Cost: {model_info['cost']}")
                print()
            
            print("🚀 Ready to integrate best model into campaign!")
        else:
            print("❌ No successful results. Check API token and try again.")
        
        return results
    
    def generate_perfect_composite(self, model_key="flux_dev_realistic", prompt_style="medical_precision"):
        """Generate the perfect face-skeleton composite for campaign"""
        
        print("🎯 GENERATING PERFECT CAMPAIGN COMPOSITE")
        print(f"🔬 Model: {self.advanced_models[model_key]['description']}")
        print(f"📸 Base: Your face from Image.jpeg")
        print(f"🎨 Style: {prompt_style}")
        print()
        
        result = self.test_model_with_your_face(model_key, prompt_style)
        
        if result:
            # Add campaign branding
            campaign_path = self.add_campaign_elements(result, model_key)
            
            print(f"🎉 PERFECT COMPOSITE READY!")
            print(f"📁 Campaign file: {campaign_path}")
            print(f"💫 Message: 'Different faces, same foundation'")
            print(f"🚀 Ready for web deployment!")
            
            return campaign_path
        else:
            print("❌ Generation failed")
            return None
    
    def add_campaign_elements(self, image_path, model_key):
        """Add anti-racism campaign elements"""
        
        try:
            img = Image.open(image_path)
            width, height = img.size
            
            # Create campaign overlay
            from PIL import ImageDraw, ImageFont
            draw = ImageDraw.Draw(img)
            
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 32)
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
            except:
                title_font = ImageFont.load_default()
                font = ImageFont.load_default()
            
            # Campaign message at bottom
            message = "Different faces, same foundation"
            msg_bbox = draw.textbbox((0, 0), message, font=title_font)
            msg_width = msg_bbox[2] - msg_bbox[0]
            msg_x = (width - msg_width) // 2
            msg_y = height - 80
            
            # Semi-transparent background for text
            draw.rectangle([msg_x - 10, msg_y - 10, msg_x + msg_width + 10, msg_y + 40], 
                          fill=(0, 0, 0, 120))
            
            # Campaign text
            draw.text((msg_x, msg_y), message, fill=(255, 255, 255), font=title_font)
            
            # Call to action
            cta = "Take Part"
            cta_bbox = draw.textbbox((0, 0), cta, font=font)
            cta_width = cta_bbox[2] - cta_bbox[0]
            cta_x = (width - cta_width) // 2
            draw.text((cta_x, msg_y + 45), cta, fill=(255, 200, 200), font=font)
            
            # Save campaign version
            campaign_path = self.output_dir / f"CAMPAIGN_READY_{model_key}_perfect_composite.png"
            img.save(campaign_path, "PNG")
            
            print(f"✅ Campaign elements added: {campaign_path}")
            return campaign_path
            
        except Exception as e:
            print(f"⚠️  Campaign branding failed: {e}")
            return image_path

def main():
    """Main function to test realistic models with your face"""
    
    generator = AdvancedRealisticModels()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "test":
            # Test all top models
            generator.test_best_models_for_your_face()
        elif command == "perfect":
            # Generate perfect campaign composite
            model = sys.argv[2] if len(sys.argv) > 2 else "flux_dev_realistic"
            style = sys.argv[3] if len(sys.argv) > 3 else "medical_precision"
            generator.generate_perfect_composite(model, style)
        elif command == "single":
            # Test single model
            model = sys.argv[2] if len(sys.argv) > 2 else "flux_dev_realistic"
            style = sys.argv[3] if len(sys.argv) > 3 else "medical_precision"
            generator.test_model_with_your_face(model, style)
        else:
            print("❌ Unknown command")
    else:
        print("🔬 Advanced Realistic Face-Skeleton Models")
        print("📸 Using your Image.jpeg as base")
        print()
        print("Commands:")
        print("  python advanced_realistic_models.py test     # Test top 3 models")
        print("  python advanced_realistic_models.py perfect  # Generate campaign-ready composite")
        print("  python advanced_realistic_models.py single flux_dev_realistic medical_precision")
        print()
        print("Available models:")
        for key, info in generator.advanced_models.items():
            print(f"  • {key}: {info['description']} ({info['cost']})")

if __name__ == "__main__":
    main()
