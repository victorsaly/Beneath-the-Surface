#!/usr/bin/env python3
"""
🎯 COMPREHENSIVE AI MODEL TESTING
Test multiple different AI models to find the perfect balance:
- Maintains resemblance to original face
- AI-enhanced quality for futuristic look
- Perfect for half-face + half-skeleton composition
"""

import os
import sys
import time
import json
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance

class ComprehensiveModelTesting:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.original_face = "../assets/faces/Image.jpeg"
        self.output_dir = Path("comprehensive_model_tests")
        self.output_dir.mkdir(exist_ok=True)
        
        # COMPREHENSIVE MODEL COLLECTION
        self.model_categories = {
            # Category 1: Premium Face Enhancement Models
            "premium_face_models": {
                "flux_dev_enhanced": {
                    "id": "black-forest-labs/flux-dev",
                    "description": "FLUX Dev - Enhanced Face",
                    "strength": 0.15,
                    "prompt": "professional headshot portrait, enhanced facial features, high quality photograph, studio lighting, sharp details, photorealistic",
                    "specialty": "High-quality face enhancement"
                },
                "flux_pro_ultra": {
                    "id": "black-forest-labs/flux-pro-ultra",
                    "description": "FLUX Pro Ultra - Premium",
                    "strength": 0.12,
                    "prompt": "professional portrait, enhanced quality, natural lighting, photorealistic, high resolution",
                    "specialty": "Ultra-premium quality"
                },
                "flux_schnell_fast": {
                    "id": "black-forest-labs/flux-schnell",
                    "description": "FLUX Schnell - Fast Quality",
                    "strength": 0.18,
                    "prompt": "enhanced portrait, professional quality, natural features, photorealistic",
                    "specialty": "Fast high-quality processing"
                }
            },
            
            # Category 2: Specialized Portrait Models
            "portrait_specialists": {
                "sdxl_portrait": {
                    "id": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                    "description": "SDXL - Portrait Specialist",
                    "strength": 0.25,
                    "prompt": "professional headshot, enhanced facial details, studio portrait, high quality photography",
                    "specialty": "Portrait-focused enhancement"
                },
                "realistic_vision": {
                    "id": "ai-forever/kandinsky-2.2:ea1addaab376f4dc227f5368bbd8eff901820fd1cc14ed8cad63b29249e9d463",
                    "description": "Kandinsky 2.2 - Realistic Vision",
                    "strength": 0.30,
                    "prompt": "realistic portrait photography, enhanced facial features, professional quality",
                    "specialty": "Realistic enhancement"
                }
            },
            
            # Category 3: Face Restoration & Enhancement
            "face_restoration": {
                "real_esrgan": {
                    "id": "nightmareai/real-esrgan:f121d640bd286e1fdc67f9799164c1d5be36ff74576ee11c803ae5b665dd46aa",
                    "description": "Real-ESRGAN - Face Restoration",
                    "strength": 1.0,  # Different parameter structure
                    "prompt": "",  # No prompt needed for restoration
                    "specialty": "Face restoration and upscaling",
                    "type": "restoration"
                },
                "gfpgan_enhance": {
                    "id": "tencentarc/gfpgan:9283608cc6b7be6b65a8e44983db012355fde4132009bf99d976b2f0896856a3",
                    "description": "GFPGAN - Face Enhancement",
                    "strength": 1.0,
                    "prompt": "",
                    "specialty": "Professional face enhancement",
                    "type": "restoration"
                }
            },
            
            # Category 4: Advanced Face Models
            "advanced_face": {
                "photomaker": {
                    "id": "tencentarc/photomaker:ddfc2b08d209f9fa8c1eca692712918bd449f695dabb4a958da31802a9570fe4",
                    "description": "PhotoMaker - ID Preservation",
                    "strength": 0.20,
                    "prompt": "professional headshot, enhanced quality, natural lighting, photorealistic portrait",
                    "specialty": "Identity-preserving enhancement",
                    "type": "photomaker"
                },
                "instant_id": {
                    "id": "instantx/instantid:1ad8a088fb2b25a686ca5e037bbf6d5f93ae24062ef7b2f5e8b6b16b89b88f98",
                    "description": "InstantID - Face Transfer",
                    "strength": 0.85,
                    "prompt": "enhanced professional portrait, high quality photography, natural lighting",
                    "specialty": "Face identity transfer",
                    "type": "instant_id"
                }
            },
            
            # Category 5: Futuristic Enhancement Models
            "futuristic_models": {
                "flux_futuristic": {
                    "id": "black-forest-labs/flux-dev",
                    "description": "FLUX - Futuristic Enhancement",
                    "strength": 0.22,
                    "prompt": "futuristic enhanced portrait, high-tech professional headshot, advanced AI quality, sleek modern look, enhanced facial features",
                    "specialty": "Futuristic AI-enhanced look"
                },
                "sdxl_futuristic": {
                    "id": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                    "description": "SDXL - Future Portrait",
                    "strength": 0.28,
                    "prompt": "futuristic portrait, AI-enhanced features, high-tech professional photo, advanced quality",
                    "specialty": "Future-tech portrait style"
                }
            }
        }
        
        # Common negative prompts for all models
        self.negative_prompt = "cartoon, anime, illustration, painting, drawing, art, sketch, low quality, blurry, distorted, deformed, ugly, bad anatomy"
    
    def test_model(self, category, model_key, model_config):
        """Test individual model"""
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        print(f"🤖 TESTING: {model_config['description']}")
        print(f"🎯 Category: {category}")
        print(f"🔬 Specialty: {model_config['specialty']}")
        print(f"⚡ Strength: {model_config['strength']}")
        print(f"🎨 Style: {model_config.get('type', 'img2img')}")
        print()
        
        try:
            with open(self.original_face, "rb") as image_file:
                print("🚀 Processing...")
                start_time = time.time()
                
                # Different model types require different input formats
                model_type = model_config.get('type', 'img2img')
                
                if model_type == 'restoration':
                    # Face restoration models
                    if 'real-esrgan' in model_config['id']:
                        output = replicate.run(
                            model_config["id"],
                            input={
                                "image": image_file,
                                "scale": 4,
                                "face_enhance": True
                            }
                        )
                    elif 'gfpgan' in model_config['id']:
                        output = replicate.run(
                            model_config["id"],
                            input={
                                "img": image_file,
                                "version": "1.4",
                                "scale": 2
                            }
                        )
                
                elif model_type == 'photomaker':
                    # PhotoMaker
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "input_image": image_file,
                            "prompt": model_config["prompt"],
                            "negative_prompt": self.negative_prompt,
                            "num_steps": 20,
                            "style_strength_ratio": 15,
                            "num_outputs": 1
                        }
                    )
                
                elif model_type == 'instant_id':
                    # InstantID
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "image": image_file,
                            "prompt": model_config["prompt"],
                            "negative_prompt": self.negative_prompt,
                            "ip_adapter_scale": model_config["strength"],
                            "controlnet_conditioning_scale": 0.8
                        }
                    )
                
                else:
                    # Standard img2img models (FLUX, SDXL)
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "image": image_file,
                            "prompt": model_config["prompt"],
                            "negative_prompt": self.negative_prompt,
                            "strength": model_config["strength"],
                            "num_inference_steps": 25,
                            "guidance_scale": 7.5,
                            "num_outputs": 1
                        }
                    )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Generation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        safe_model_name = model_key.replace("-", "_").replace("/", "_")
                        result_filename = f"{category}_{safe_model_name}_{timestamp}.png"
                        result_path = self.output_dir / result_filename
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Result saved: {result_path}")
                        
                        # Save metadata
                        metadata = {
                            "model": model_config["description"],
                            "model_id": model_config["id"],
                            "category": category,
                            "specialty": model_config["specialty"],
                            "strength": model_config["strength"],
                            "prompt": model_config["prompt"],
                            "generation_time": generation_time,
                            "timestamp": timestamp,
                            "type": model_type
                        }
                        
                        metadata_path = result_path.with_suffix('.json')
                        with open(metadata_path, 'w') as f:
                            json.dump(metadata, f, indent=2)
                        
                        return {
                            "path": result_path,
                            "metadata": metadata,
                            "success": True
                        }
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def test_category(self, category_name):
        """Test all models in a category"""
        
        print(f"\n🎯" + "="*60 + "🎯")
        print(f"🧪        TESTING CATEGORY: {category_name.upper()}")
        print(f"🎯" + "="*60 + "🎯")
        
        category = self.model_categories[category_name]
        results = []
        
        for model_key, model_config in category.items():
            print(f"\n📱 Model {len(results)+1}/{len(category)}: {model_key}")
            print("-" * 50)
            
            result = self.test_model(category_name, model_key, model_config)
            if result:
                results.append(result)
                print("✅ SUCCESS!")
            else:
                print("❌ FAILED")
            
            # Rate limiting
            time.sleep(2)
        
        return results
    
    def test_all_models(self):
        """Test all model categories"""
        
        print("🚀" + "="*80 + "🚀")
        print("🎊           COMPREHENSIVE AI MODEL TESTING              🎊")
        print("🎯           Find the Perfect Face Enhancement            🎯")
        print("🔬           Resemblance + AI Quality + Futuristic        🔬")
        print("🚀" + "="*80 + "🚀")
        print()
        
        all_results = {}
        total_successful = 0
        
        # Test each category
        for category_name in self.model_categories.keys():
            print(f"\n🎯 Starting category: {category_name}")
            category_results = self.test_category(category_name)
            all_results[category_name] = category_results
            total_successful += len(category_results)
            
            if category_results:
                print(f"✅ Category {category_name}: {len(category_results)} successful")
            else:
                print(f"❌ Category {category_name}: No successful results")
        
        # Create comprehensive comparison
        print(f"\n\n🏆" + "="*80 + "🏆")
        print(f"🎊              COMPREHENSIVE TESTING COMPLETE              🎊")
        print(f"🏆" + "="*80 + "🏆")
        
        if total_successful > 0:
            print(f"\n✅ Total successful models: {total_successful}")
            print(f"📁 All results in: {self.output_dir}/")
            
            # Create master comparison
            comparison_path = self.create_master_comparison(all_results)
            if comparison_path:
                print(f"📊 Master comparison: {comparison_path}")
            
            # Display results by category
            print(f"\n🎯 RESULTS BY CATEGORY:")
            for category_name, results in all_results.items():
                if results:
                    print(f"\n📂 {category_name.upper()}:")
                    for i, result in enumerate(results, 1):
                        metadata = result["metadata"]
                        print(f"  {i}. {metadata['model']}")
                        print(f"     Specialty: {metadata['specialty']}")
                        print(f"     Time: {metadata['generation_time']:.1f}s")
                        print(f"     File: {result['path'].name}")
            
            print(f"\n🚀 NEXT STEPS:")
            print("1. 🖼️  Review all generated faces in the output folder")
            print("2. 🎯 Choose the face that best balances:")
            print("   - Resemblance to your original")
            print("   - AI-enhanced quality")
            print("   - Futuristic professional look")
            print("3. 🦴 Generate matching skeleton for chosen face")
            print("4. 🎨 Create perfect half-face + half-skeleton composite")
            
            return all_results
        else:
            print("\n❌ No successful results across all models")
            return None
    
    def create_master_comparison(self, all_results):
        """Create master comparison of all successful results"""
        
        try:
            # Collect all successful images
            successful_results = []
            for category_results in all_results.values():
                successful_results.extend(category_results)
            
            if not successful_results:
                return None
            
            # Load original for comparison
            original = Image.open(self.original_face)
            
            # Calculate grid layout
            total_images = len(successful_results) + 1  # +1 for original
            cols = min(4, total_images)  # Max 4 columns
            rows = (total_images + cols - 1) // cols
            
            # Image dimensions
            img_size = (300, 300)
            margin = 20
            label_height = 80
            
            comparison_width = cols * img_size[0] + (cols + 1) * margin
            comparison_height = rows * (img_size[1] + label_height) + (rows + 1) * margin + 100
            
            comparison = Image.new('RGB', (comparison_width, comparison_height), (248, 248, 248))
            draw = ImageDraw.Draw(comparison)
            
            # Fonts
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
                small_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 12)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
                small_font = ImageFont.load_default()
            
            # Title
            title = "COMPREHENSIVE AI MODEL COMPARISON"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (comparison_width - title_width) // 2
            draw.text((title_x, 20), title, fill=(40, 40, 40), font=title_font)
            
            # Subtitle
            subtitle = f"Choose the Best Face Enhancement | {len(successful_results)} AI Models Tested"
            subtitle_bbox = draw.textbbox((0, 0), subtitle, font=label_font)
            subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
            subtitle_x = (comparison_width - subtitle_width) // 2
            draw.text((subtitle_x, 55), subtitle, fill=(80, 80, 80), font=label_font)
            
            # Place original first
            original_resized = original.resize(img_size, Image.Resampling.LANCZOS)
            x = margin
            y = 100
            comparison.paste(original_resized, (x, y))
            
            # Label original
            label_x = x + img_size[0] // 2
            label_y = y + img_size[1] + 10
            draw.text((label_x, label_y), "YOUR ORIGINAL", anchor="mt", fill=(60, 60, 60), font=label_font)
            draw.text((label_x, label_y + 20), "(Base for comparison)", anchor="mt", fill=(120, 120, 120), font=small_font)
            
            # Place AI results
            for i, result in enumerate(successful_results):
                col = (i + 1) % cols
                row = (i + 1) // cols
                
                x = margin + col * (img_size[0] + margin)
                y = 100 + row * (img_size[1] + label_height + margin)
                
                # Load and resize image
                ai_image = Image.open(result["path"])
                ai_resized = ai_image.resize(img_size, Image.Resampling.LANCZOS)
                comparison.paste(ai_resized, (x, y))
                
                # Label
                metadata = result["metadata"]
                label_x = x + img_size[0] // 2
                label_y = y + img_size[1] + 10
                
                # Model name
                model_name = metadata["model"].replace(" - ", "\n")
                lines = model_name.split('\n')
                for j, line in enumerate(lines[:2]):  # Max 2 lines
                    draw.text((label_x, label_y + j * 15), line, anchor="mt", fill=(60, 60, 60), font=small_font)
                
                # Category and time
                category_short = metadata["category"].replace("_", " ").title()[:15]
                draw.text((label_x, label_y + 35), category_short, anchor="mt", fill=(100, 100, 100), font=small_font)
                draw.text((label_x, label_y + 50), f"{metadata['generation_time']:.1f}s", anchor="mt", fill=(150, 150, 150), font=small_font)
            
            # Save comparison
            timestamp = int(time.time())
            comparison_filename = f"master_comparison_{timestamp}.png"
            comparison_path = self.output_dir / comparison_filename
            comparison.save(comparison_path, "PNG")
            
            return comparison_path
            
        except Exception as e:
            print(f"⚠️  Master comparison creation failed: {e}")
            return None

def main():
    """Main function"""
    
    system = ComprehensiveModelTesting()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "all":
            # Test all models
            system.test_all_models()
        elif command in system.model_categories:
            # Test specific category
            system.test_category(command)
        elif command == "list":
            # List all available models
            print("🤖 AVAILABLE MODEL CATEGORIES:")
            for category, models in system.model_categories.items():
                print(f"\n📂 {category.upper()}:")
                for model_key, model_config in models.items():
                    print(f"  • {model_config['description']}")
                    print(f"    Specialty: {model_config['specialty']}")
        else:
            print("❌ Unknown command")
    else:
        print("🎯 Comprehensive AI Model Testing")
        print("🔬 Find the perfect face enhancement model")
        print()
        print("Commands:")
        print("  python comprehensive_models.py all              # Test all models")
        print("  python comprehensive_models.py premium_face_models    # Test premium models")
        print("  python comprehensive_models.py portrait_specialists   # Test portrait models")
        print("  python comprehensive_models.py face_restoration       # Test restoration models")
        print("  python comprehensive_models.py advanced_face          # Test advanced models")
        print("  python comprehensive_models.py futuristic_models      # Test futuristic models")
        print("  python comprehensive_models.py list                   # List all models")
        print()
        print("🎯 Goal: Resemblance + AI Enhancement + Futuristic Quality")

if __name__ == "__main__":
    main()
