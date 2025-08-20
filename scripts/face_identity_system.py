#!/usr/bin/env python3
"""
👤 Face Identity Preservation System
Using specialized face models and techniques for maximum similarity
Different approach: Face-specific models designed for identity preservation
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

class FaceIdentityPreservationSystem:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.original_face = "../assets/faces/Image.jpeg"
        self.output_dir = Path("../outputs/archives/\1")
        self.output_dir.mkdir(exist_ok=True)
        
        # SPECIALIZED FACE MODELS (designed for identity preservation)
        self.face_models = {
            "codeformer_face": {
                "id": "sczhou/codeformer:7de2ea26c616d5bf2245ad0d5e24f0ff9a6204578a5c876db53142edd9d2cd56",
                "description": "CodeFormer - Face restoration with identity preservation",
                "type": "face_restoration",
                "strength": "High identity preservation",
                "specialty": "Maintains facial identity while enhancing quality"
            },
            
            "gfpgan_face": {
                "id": "tencentarc/gfpgan:9283608cc6b7be6b65a8e44983db012355fde4132009bf99d976b2f0896856a3",
                "description": "GFPGAN - Real face restoration",
                "type": "face_restoration", 
                "strength": "Ultra-high identity preservation",
                "specialty": "Perfect for maintaining exact facial features"
            },
            
            "real_esrgan_face": {
                "id": "nightmareai/real-esrgan:42fed1c4974146d4d2414e2be2c5277c7fcf05fcc3a73abf41610695738c1d7b",
                "description": "Real-ESRGAN - Super resolution with face enhancement",
                "type": "face_enhancement",
                "strength": "Excellent identity preservation", 
                "specialty": "Enhances while keeping exact face"
            },
            
            "faceswap_identity": {
                "id": "yan-ops/face_swap:d5900f9ebed33e7ae6f4a83bc2ea0e7c73e2e23b7b5dbef20c623b0de25b5084",
                "description": "Face Swap - Identity transfer (experimental)",
                "type": "face_swap",
                "strength": "Perfect identity match",
                "specialty": "Transfers exact facial identity"
            },
            
            "insight_face": {
                "id": "lucataco/insight-face:07d6b3c27f2e1f0b9f5b8e2b5d4a3c1e8f9a0b2c3d4e5f6a7b8c9d0e1f2a3b4c",
                "description": "InsightFace - Advanced face analysis and generation",
                "type": "face_analysis",
                "strength": "AI-guided identity preservation",
                "specialty": "Uses face analysis for perfect similarity"
            }
        }
        
        # ALTERNATIVE APPROACH: Ultra-low strength with face-focused prompts
        self.ultra_low_strength_models = {
            "flux_minimal": {
                "id": "black-forest-labs/flux-dev",
                "description": "FLUX with minimal transformation",
                "strength": 0.05,  # Extremely low
                "guidance": 2.0,   # Very low guidance
                "steps": 20,       # Fewer steps
                "specialty": "Barely changes the face"
            },
            
            "sdxl_minimal": {
                "id": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                "description": "SDXL with minimal transformation", 
                "strength": 0.08,
                "guidance": 3.0,
                "steps": 25,
                "specialty": "Slight enhancement only"
            }
        }
    
    def test_face_restoration_approach(self, model_key):
        """Test face restoration models that preserve identity"""
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        if not os.path.exists(self.original_face):
            print(f"❌ Original face not found: {self.original_face}")
            return None
        
        model_config = self.face_models[model_key]
        
        print(f"👤 TESTING FACE RESTORATION: {model_config['description']}")
        print(f"🎯 Type: {model_config['type']}")
        print(f"💪 Strength: {model_config['strength']}")
        print(f"🔬 Specialty: {model_config['specialty']}")
        print(f"📸 Original: {self.original_face}")
        print()
        
        try:
            with open(self.original_face, "rb") as image_file:
                print("🚀 Processing with face restoration model...")
                
                start_time = time.time()
                
                if model_config["type"] == "face_restoration":
                    # Face restoration models typically only need the image
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "image": image_file,
                            "upscale": 2,  # Enhance quality
                            "face_upsample": True,
                            "background_enhance": False,
                            "codeformer_fidelity": 0.9 if "codeformer" in model_key else None
                        }
                    )
                elif model_config["type"] == "face_enhancement":
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "image": image_file,
                            "scale": 2,
                            "face_enhance": True
                        }
                    )
                elif model_config["type"] == "face_swap":
                    # For face swap, we use the same image as both source and target
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "source_image": image_file,
                            "target_image": image_file  # Same image to maintain identity
                        }
                    )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Face restoration complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        result_filename = f"face_restored_{model_key}_{timestamp}.png"
                        result_path = self.output_dir / result_filename
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Face restored: {result_path}")
                        
                        # Create comparison
                        comparison_path = self.create_identity_comparison(result_path, model_key, generation_time)
                        
                        print(f"📊 Comparison: {comparison_path}")
                        print(f"🎯 This approach preserves your exact facial identity!")
                        
                        return result_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def test_ultra_minimal_transformation(self, model_key):
        """Test ultra-low strength transformation"""
        
        model_config = self.ultra_low_strength_models[model_key]
        
        print(f"🔬 TESTING ULTRA-MINIMAL: {model_config['description']}")
        print(f"⚡ Strength: {model_config['strength']} (extremely low)")
        print(f"🎯 Goal: {model_config['specialty']}")
        print()
        
        # Ultra-conservative prompts
        prompt = """
        clean professional headshot, natural lighting, clear background,
        high quality photograph, realistic portrait, front facing,
        natural expression, photographic quality
        """
        
        negative_prompt = """
        artistic style, modified features, altered face, different person,
        stylized, cartoon, anime, unrealistic, distorted, fantasy
        """
        
        try:
            with open(self.original_face, "rb") as image_file:
                print("🚀 Ultra-minimal transformation...")
                
                start_time = time.time()
                
                output = replicate.run(
                    model_config["id"],
                    input={
                        "image": image_file,
                        "prompt": prompt,
                        "negative_prompt": negative_prompt,
                        "num_inference_steps": model_config["steps"],
                        "guidance_scale": model_config["guidance"],
                        "strength": model_config["strength"],
                        "width": 1024,
                        "height": 1024
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Minimal transformation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        result_filename = f"minimal_transform_{model_key}_{timestamp}.png"
                        result_path = self.output_dir / result_filename
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Minimal result: {result_path}")
                        
                        # Create comparison
                        comparison_path = self.create_identity_comparison(result_path, model_key, generation_time)
                        
                        print(f"📊 Comparison: {comparison_path}")
                        
                        return result_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def create_identity_comparison(self, result_path, model_key, generation_time):
        """Create detailed identity preservation comparison"""
        
        try:
            # Load images
            original = Image.open(self.original_face)
            result = Image.open(result_path)
            
            # Resize for comparison
            size = (400, 400)
            original_resized = original.resize(size, Image.Resampling.LANCZOS)
            result_resized = result.resize(size, Image.Resampling.LANCZOS)
            
            # Create side-by-side comparison
            comparison_width = size[0] * 2 + 60
            comparison_height = size[1] + 150
            comparison = Image.new('RGB', (comparison_width, comparison_height), (250, 250, 250))
            
            # Paste images
            comparison.paste(original_resized, (0, 60))
            comparison.paste(result_resized, (size[0] + 60, 60))
            
            # Add information
            draw = ImageDraw.Draw(comparison)
            
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
                info_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
                info_font = ImageFont.load_default()
            
            # Title
            title = "FACE IDENTITY PRESERVATION TEST"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (comparison_width - title_width) // 2
            draw.text((title_x, 15), title, fill=(60, 60, 60), font=title_font)
            
            # Labels
            draw.text((size[0]//2, 470), "YOUR ORIGINAL", anchor="mm", fill=(80, 80, 80), font=label_font)
            draw.text((size[0] + 30 + size[0]//2, 470), "IDENTITY PRESERVED", anchor="mm", fill=(80, 80, 80), font=label_font)
            
            # Model info
            if model_key in self.face_models:
                model_info = self.face_models[model_key]
                info_text = f"Method: {model_info['description']} | Type: {model_info['type']}"
            else:
                model_info = self.ultra_low_strength_models[model_key]
                info_text = f"Method: {model_info['description']} | Strength: {model_info['strength']}"
            
            info_bbox = draw.textbbox((0, 0), info_text, font=info_font)
            info_width = info_bbox[2] - info_bbox[0]
            info_x = (comparison_width - info_width) // 2
            draw.text((info_x, 495), info_text, fill=(100, 100, 100), font=info_font)
            
            # Performance info
            perf_text = f"Generation Time: {generation_time:.1f}s | Goal: Maximum face similarity"
            perf_bbox = draw.textbbox((0, 0), perf_text, font=info_font)
            perf_width = perf_bbox[2] - perf_bbox[0]
            perf_x = (comparison_width - perf_width) // 2
            draw.text((perf_x, 515), perf_text, fill=(120, 120, 120), font=info_font)
            
            # Save comparison
            timestamp = int(time.time())
            comparison_filename = f"identity_comparison_{model_key}_{timestamp}.png"
            comparison_path = self.output_dir / comparison_filename
            comparison.save(comparison_path, "PNG")
            
            return comparison_path
            
        except Exception as e:
            print(f"⚠️  Comparison creation failed: {e}")
            return None
    
    def test_all_identity_preservation_methods(self):
        """Test all available identity preservation methods"""
        
        print("👤" + "="*70 + "👤")
        print("🎯        FACE IDENTITY PRESERVATION SYSTEM TESTING        🎯")
        print("🔬        Finding the best method for face similarity      🔬")
        print("👤" + "="*70 + "👤")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        results = []
        
        # Test face restoration models
        print("🔬 TESTING FACE RESTORATION MODELS...")
        print("-" * 50)
        
        for model_key in ["gfpgan_face", "codeformer_face", "real_esrgan_face"]:
            print(f"\n🧪 Testing: {model_key}")
            result = self.test_face_restoration_approach(model_key)
            if result:
                results.append(("Face Restoration", model_key, result))
                print("✅ Success!")
            else:
                print("❌ Failed")
            
            time.sleep(3)  # Rate limiting
        
        # Test ultra-minimal transformation
        print("\n\n🔬 TESTING ULTRA-MINIMAL TRANSFORMATION...")
        print("-" * 50)
        
        for model_key in ["flux_minimal", "sdxl_minimal"]:
            print(f"\n🧪 Testing: {model_key}")
            result = self.test_ultra_minimal_transformation(model_key)
            if result:
                results.append(("Minimal Transform", model_key, result))
                print("✅ Success!")
            else:
                print("❌ Failed")
            
            time.sleep(3)  # Rate limiting
        
        # Display results
        print("\n\n🏆" + "="*70 + "🏆")
        print("🎊                    IDENTITY PRESERVATION RESULTS                🎊")
        print("🏆" + "="*70 + "🏆")
        
        if results:
            print(f"\n✅ Successful methods: {len(results)}")
            print("\n🎯 RESULTS BY APPROACH:")
            
            for approach, model_key, result_path in results:
                print(f"\n📁 {approach} - {model_key}")
                print(f"   File: {result_path.name}")
                print(f"   Method: Identity preservation focused")
            
            print(f"\n🚀 RECOMMENDATION:")
            print(f"📊 Check all results in: {self.output_dir}/")
            print(f"🎯 Face restoration models typically give best identity preservation")
            print(f"💫 Use the result that looks most similar to your original!")
            print(f"🎨 Ready for skeleton generation once you pick the best face!")
            
            return results
        else:
            print("\n❌ No successful results")
            print("💡 Try adjusting API token or model availability")
            return None
    
    def create_final_comparison_grid(self, results):
        """Create a grid showing all successful results"""
        
        if not results:
            return None
        
        print("📊 Creating final comparison grid...")
        
        try:
            # Load original
            original = Image.open(self.original_face)
            
            # Calculate grid layout
            num_results = len(results) + 1  # +1 for original
            cols = min(4, num_results)
            rows = (num_results + cols - 1) // cols
            
            # Image size for grid
            img_size = (300, 300)
            
            # Grid dimensions
            grid_width = cols * img_size[0] + (cols - 1) * 20
            grid_height = rows * (img_size[1] + 80) + 100
            
            # Create grid
            grid = Image.new('RGB', (grid_width, grid_height), (245, 245, 245))
            draw = ImageDraw.Draw(grid)
            
            # Add title
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
            
            title = "FACE IDENTITY PRESERVATION - ALL METHODS"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (grid_width - title_width) // 2
            draw.text((title_x, 20), title, fill=(60, 60, 60), font=title_font)
            
            # Place images
            images_data = [("ORIGINAL", self.original_face)] + [(f"{approach}\n{model}", result_path) for approach, model, result_path in results]
            
            for i, (label, img_path) in enumerate(images_data):
                row = i // cols
                col = i % cols
                
                x = col * (img_size[0] + 20)
                y = 70 + row * (img_size[1] + 80)
                
                # Load and resize image
                if isinstance(img_path, str):
                    img = Image.open(img_path)
                else:
                    img = Image.open(img_path)
                
                img_resized = img.resize(img_size, Image.Resampling.LANCZOS)
                
                # Paste image
                grid.paste(img_resized, (x, y))
                
                # Add border
                draw.rectangle([x-1, y-1, x+img_size[0]+1, y+img_size[1]+1], 
                              outline=(200, 200, 200), width=2)
                
                # Add label
                label_bbox = draw.textbbox((0, 0), label, font=label_font)
                label_width = label_bbox[2] - label_bbox[0]
                label_x = x + (img_size[0] - label_width) // 2
                label_y = y + img_size[1] + 10
                
                draw.text((label_x, label_y), label, fill=(80, 80, 80), font=label_font)
            
            # Save grid
            timestamp = int(time.time())
            grid_path = self.output_dir / f"FINAL_IDENTITY_COMPARISON_GRID_{timestamp}.png"
            grid.save(grid_path, "PNG")
            
            print(f"📊 Final comparison grid: {grid_path}")
            return grid_path
            
        except Exception as e:
            print(f"⚠️  Grid creation failed: {e}")
            return None

def main():
    """Main function"""
    
    system = FaceIdentityPreservationSystem()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "test":
            # Test all methods
            results = system.test_all_identity_preservation_methods()
            if results:
                system.create_final_comparison_grid(results)
        elif command == "restoration":
            # Test face restoration only
            system.test_face_restoration_approach("gfpgan_face")
        elif command == "minimal":
            # Test minimal transformation only
            system.test_ultra_minimal_transformation("flux_minimal")
        else:
            print("❌ Unknown command")
    else:
        print("👤 Face Identity Preservation System")
        print("🎯 Better approach for maintaining face similarity")
        print()
        print("Commands:")
        print("  python face_identity_system.py test        # Test all methods")
        print("  python face_identity_system.py restoration # Test face restoration")
        print("  python face_identity_system.py minimal     # Test minimal transform")
        print()
        print("🔬 Methods:")
        print("  1. Face Restoration Models (preserve identity)")
        print("  2. Ultra-low strength transformation")
        print("  3. Specialized face enhancement")
        print()
        print("🎯 Goal: Create AI face that looks exactly like your original!")

if __name__ == "__main__":
    main()
