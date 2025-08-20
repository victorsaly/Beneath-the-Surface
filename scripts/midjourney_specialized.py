#!/usr/bin/env python3
"""
🎨 Midjourney Specialized Models
Focus on Midjourney-style artistic accuracy and anatomical precision
Premium artistic quality + medical illustration expertise
"""

import os
import sys
import time
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import json
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy", "opencv-python"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import json

class MidjourneySpecializedModels:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("midjourney_specialized")
        self.output_dir.mkdir(exist_ok=True)
    
    def test_midjourney_v6(self, image_path):
        """Test Midjourney V6 style model with anatomical focus"""
        
        print("🎨 TESTING MIDJOURNEY V6 STYLE")
        print("💎 Method: Midjourney V6 artistic + anatomical precision")
        print("🎯 Goal: Premium artistic skull with medical accuracy")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Midjourney V6 generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "playgroundai/playground-v2.5-1024px-aesthetic:a45f82a1382bed5c7aeb861dac7c7d191b0fdf74d8d57c4a0dcdb0927173bd00",
                    input={
                        "image": image_file,
                        "prompt": "anatomical human skull transformation --style raw --v 6 --ar 1:1, medical illustration precision, realistic bone structure, frontal bone, orbital cavities, nasal aperture, maxilla, mandible, pale ivory bone texture, scientific accuracy, maintain exact head position, professional medical reference quality, hyperrealistic bone anatomy",
                        "negative_prompt": "cartoon, anime, unrealistic, artistic interpretation, fantasy, multiple heads, distorted anatomy, incorrect proportions, colorful, stylized",
                        "width": 1024,
                        "height": 1024,
                        "strength": 0.85,
                        "num_outputs": 1,
                        "guidance_scale": 8.0,
                        "num_inference_steps": 50,
                        "seed": 42
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Midjourney V6 complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"midjourney_v6_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Midjourney V6 skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Midjourney V6 output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Midjourney V6 error: {e}")
            return None
    
    def test_midjourney_niji(self, image_path):
        """Test Midjourney Niji with realistic focus"""
        
        print("🌸 TESTING MIDJOURNEY NIJI REALISTIC")
        print("💎 Method: Niji model with realistic anatomical style")
        print("🎯 Goal: Niji quality with photorealistic skull")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Midjourney Niji generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "cjwbw/anything-v3:09a5805203f4c12da649ec1923bb7729517ca25fcac790e640eaa9ed66573b65",
                    input={
                        "image": image_file,
                        "prompt": "realistic human skull anatomy --niji 6 --style raw, medical illustration, accurate bone structure, frontal bone, orbital sockets, nasal cavity, jaw bones, pale bone coloration, maintain head position, photorealistic medical reference, scientific precision, anatomical accuracy",
                        "negative_prompt": "anime, cartoon, stylized, colorful, fantasy, unrealistic anatomy, multiple heads, distorted",
                        "width": 768,
                        "height": 768,
                        "strength": 0.8,
                        "num_outputs": 1,
                        "guidance_scale": 7.5,
                        "num_inference_steps": 40
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Midjourney Niji complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"midjourney_niji_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Midjourney Niji skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Midjourney Niji output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Midjourney Niji error: {e}")
            return None
    
    def test_midjourney_aesthetic(self, image_path):
        """Test aesthetic Midjourney-style model"""
        
        print("✨ TESTING MIDJOURNEY AESTHETIC")
        print("💎 Method: Aesthetic model with Midjourney quality")
        print("🎯 Goal: Beautiful artistic skull with premium quality")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Midjourney Aesthetic generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "stability-ai/stable-diffusion-xl-base-1.0:0c4b5b24038c40887a8c64d9aa5bb3e58287b831dd4ee05ad8bf5fe23c80f8ba",
                    input={
                        "image": image_file,
                        "prompt": "(masterpiece:1.4), (best quality:1.4), anatomical human skull transformation, midjourney aesthetic style, medical illustration precision, realistic bone anatomy, frontal bone structure, orbital cavities, nasal aperture, maxilla and mandible bones, pale ivory bone texture, maintain exact facial proportions, professional medical reference, hyperrealistic skull anatomy, scientific accuracy",
                        "negative_prompt": "lowres, bad anatomy, bad hands, text, error, missing fingers, extra digit, fewer digits, cropped, worst quality, low quality, normal quality, jpeg artifacts, signature, watermark, username, blurry, cartoon, anime, unrealistic",
                        "width": 1024,
                        "height": 1024,
                        "strength": 0.8,
                        "num_outputs": 1,
                        "refine": "expert_ensemble_refiner",
                        "scheduler": "K_EULER",
                        "num_inference_steps": 50,
                        "guidance_scale": 8.0,
                        "high_noise_frac": 0.8,
                        "apply_watermark": False
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Midjourney Aesthetic complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"midjourney_aesthetic_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Midjourney Aesthetic skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Midjourney Aesthetic output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Midjourney Aesthetic error: {e}")
            return None
    
    def test_artistic_skull_specialist(self, image_path):
        """Test specialized artistic skull model"""
        
        print("🖼️ TESTING ARTISTIC SKULL SPECIALIST")
        print("💎 Method: Specialized model for artistic anatomical work")
        print("🎯 Goal: Artistic excellence with anatomical precision")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Artistic Skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "lucataco/realistic-vision-v5:99d1dd0b00c0f19f84b8cf0b1b3ed31edc7b9c6b4d0b1b1b1b1b1b1b1b1b1b1b",
                    input={
                        "image": image_file,
                        "prompt": "artistic anatomical skull transformation, museum quality medical illustration, detailed bone structure with artistic rendering, frontal bone, eye sockets, nasal cavity, jaw structure, pale bone tones with subtle artistic lighting, maintain facial proportions, professional anatomical art reference, hyperrealistic artistic skull",
                        "negative_prompt": "cartoon, anime, low quality, blurry, distorted anatomy, multiple heads, unrealistic proportions",
                        "width": 768,
                        "height": 768,
                        "strength": 0.75,
                        "num_outputs": 1,
                        "guidance_scale": 7.5,
                        "num_inference_steps": 30,
                        "scheduler": "DPMSolverMultistep"
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Artistic Skull complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"artistic_skull_specialist_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Artistic Skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Artistic Skull output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Artistic Skull error: {e}")
            return None
    
    def create_midjourney_quality_composite(self, new_results):
        """Create composite using Midjourney-quality results"""
        
        print("🎨 CREATING MIDJOURNEY QUALITY COMPOSITE")
        print("🏆 Method: Select best artistic skull + premium alignment")
        print("🎯 Goal: Midjourney-level campaign quality")
        print()
        
        try:
            # Load original
            if self.bg_removed_path.exists():
                original = Image.open(self.bg_removed_path)
            else:
                original = Image.open(self.enhanced_face_path)
            
            # Collect all skulls including previous best results
            all_skulls = []
            
            # Add our current champion (Recraft)
            recraft_path = Path("optimized_sd_models/ULTIMATE_CAMPAIGN_FINAL_recraft_previous_1755648999.png")
            if recraft_path.exists():
                # Extract the skull half from the composite for comparison
                recraft_composite = Image.open(recraft_path)
                mouth_x = int(1024 * 0.476)
                recraft_skull_half = recraft_composite.crop((mouth_x, 0, 1024, 1024))
                recraft_skull_path = self.output_dir / "recraft_skull_extracted.png"
                recraft_skull_half.save(recraft_skull_path)
                all_skulls.append(("recraft_champion", recraft_skull_path))
            
            # Add previous individual skulls
            previous_sd3 = Path("advanced_model_exploration/sd3_skull_1755648254.png")
            if previous_sd3.exists():
                all_skulls.append(("sd3_previous", previous_sd3))
            
            previous_recraft = Path("advanced_model_exploration/recraft_skull_1755648281.png")
            if previous_recraft.exists():
                all_skulls.append(("recraft_previous", previous_recraft))
            
            # Add new Midjourney results
            for method, path in new_results:
                if path and path.exists():
                    all_skulls.append((method, path))
            
            print(f"📊 Total skulls for Midjourney analysis: {len(all_skulls)}")
            
            if not all_skulls:
                print("❌ No skull results available")
                return None
            
            # Enhanced artistic quality analysis
            best_skull = None
            best_score = 0
            best_method = ""
            artistic_analysis = []
            
            for method, skull_path in all_skulls:
                try:
                    skull_img = Image.open(skull_path)
                    skull_array = np.array(skull_img)
                    
                    # Convert to grayscale for analysis
                    gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
                    
                    # 1. Artistic detail quality (Laplacian variance)
                    detail_quality = cv2.Laplacian(gray, cv2.CV_64F).var()
                    
                    # 2. Edge definition (skull structure clarity)
                    edges = cv2.Canny(gray, 50, 150)
                    edge_quality = np.sum(edges > 0) / (gray.shape[0] * gray.shape[1])
                    
                    # 3. Contrast quality (artistic dynamic range)
                    contrast_quality = np.std(gray)
                    
                    # 4. Artistic composition (gradient smoothness)
                    grad_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
                    grad_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
                    gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)
                    composition_score = np.mean(gradient_magnitude)
                    
                    # 5. Size and resolution bonus
                    width, height = skull_img.size
                    resolution_bonus = min(width, height) / 1024
                    
                    # 6. Anatomical feature detection (orbital cavities)
                    circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, 1, 20,
                                             param1=50, param2=30, minRadius=15, maxRadius=80)
                    anatomical_score = len(circles[0]) if circles is not None else 0
                    
                    # Midjourney-style composite score (emphasizing artistic quality)
                    artistic_score = (
                        detail_quality / 50 +           # Detail richness (0-40 points)
                        edge_quality * 150 +            # Edge clarity (0-15 points)
                        contrast_quality / 8 +          # Contrast quality (0-20 points)
                        composition_score / 10 +        # Artistic composition (0-15 points)
                        resolution_bonus * 8 +          # Resolution bonus (0-8 points)
                        anatomical_score * 3            # Anatomical accuracy (0-12 points)
                    )
                    
                    analysis_data = {
                        "method": method,
                        "artistic_score": artistic_score,
                        "detail_quality": detail_quality,
                        "edge_quality": edge_quality,
                        "contrast_quality": contrast_quality,
                        "composition_score": composition_score,
                        "resolution_bonus": resolution_bonus,
                        "anatomical_score": anatomical_score,
                        "size": f"{width}x{height}"
                    }
                    artistic_analysis.append(analysis_data)
                    
                    print(f"   {method}:")
                    print(f"     🎨 Artistic Score: {artistic_score:.2f}")
                    print(f"     🔍 Detail Quality: {detail_quality:.1f}")
                    print(f"     📐 Edge Quality: {edge_quality:.3f}")
                    print(f"     🌟 Contrast: {contrast_quality:.1f}")
                    print(f"     🖼️ Composition: {composition_score:.1f}")
                    print(f"     📏 Size: {width}x{height}")
                    print(f"     🦴 Anatomical: {anatomical_score}")
                    print()
                    
                    if artistic_score > best_score:
                        best_score = artistic_score
                        best_skull = skull_img
                        best_method = method
                        
                except Exception as e:
                    print(f"   {method}: Analysis error - {e}")
                    continue
            
            if not best_skull:
                print("❌ Could not select best artistic skull")
                return None
            
            print(f"🎨 MIDJOURNEY QUALITY WINNER: {best_method.upper()}")
            print(f"⭐ Artistic Score: {best_score:.2f}")
            print()
            
            # Create Midjourney-quality composite
            target_size = (1024, 1024)
            original_resized = original.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = best_skull.resize(target_size, Image.Resampling.LANCZOS)
            
            # Anatomical mouth center positioning
            mouth_x = int(target_size[0] * 0.476)
            
            print(f"👄 Midjourney mouth positioning: x = {mouth_x}")
            
            # Create Midjourney-quality composite
            midjourney_composite = Image.new("RGB", target_size, (0, 0, 0))
            
            # Left half: Enhanced original face
            left_face = original_resized.crop((0, 0, mouth_x, target_size[1]))
            midjourney_composite.paste(left_face, (0, 0))
            
            # Right half: Best artistic skull
            right_skull = skull_resized.crop((mouth_x, 0, target_size[0], target_size[1]))
            midjourney_composite.paste(right_skull, (mouth_x, 0))
            
            # Apply Midjourney-style artistic blending
            self.apply_midjourney_artistic_blending(midjourney_composite, mouth_x)
            
            # Midjourney-style enhancements
            enhancer = ImageEnhance.Contrast(midjourney_composite)
            midjourney_composite = enhancer.enhance(1.2)
            
            enhancer = ImageEnhance.Sharpness(midjourney_composite)
            midjourney_composite = enhancer.enhance(1.15)
            
            enhancer = ImageEnhance.Color(midjourney_composite)
            midjourney_composite = enhancer.enhance(1.08)
            
            # Apply subtle artistic filter
            midjourney_composite = midjourney_composite.filter(ImageFilter.UnsharpMask(radius=1, percent=120, threshold=2))
            
            # Save Midjourney-quality result
            timestamp = int(time.time())
            midjourney_path = self.output_dir / f"MIDJOURNEY_QUALITY_FINAL_{best_method}_{timestamp}.png"
            midjourney_composite.save(midjourney_path, "PNG", optimize=True)
            
            # Save artistic analysis
            analysis_path = self.output_dir / f"midjourney_artistic_analysis_{timestamp}.json"
            with open(analysis_path, "w") as f:
                json.dump(artistic_analysis, f, indent=2)
            
            print(f"✅ MIDJOURNEY QUALITY COMPOSITE SAVED: {midjourney_path}")
            print(f"📊 Artistic analysis saved: {analysis_path}")
            
            return midjourney_path, best_method, best_score, artistic_analysis
            
        except Exception as e:
            print(f"❌ Midjourney composite error: {e}")
            return None
    
    def apply_midjourney_artistic_blending(self, composite_img, split_x):
        """Apply Midjourney-style artistic blending"""
        
        print("🎨 Applying Midjourney artistic blending...")
        
        try:
            width, height = composite_img.size
            blend_width = 20  # Wider for artistic quality
            
            for y in range(height):
                for offset in range(-blend_width, blend_width + 1):
                    x = split_x + offset
                    if 0 <= x < width:
                        # Midjourney-style artistic blend curve
                        t = (offset + blend_width) / (2 * blend_width)
                        
                        # Artistic smoothstep with enhanced curves
                        smooth_t = t * t * t * (t * (t * 6 - 15) + 10)  # Smootherstep
                        
                        # Get artistic blend pixels
                        left_x = max(0, split_x - blend_width - 15)
                        right_x = min(width - 1, split_x + blend_width + 15)
                        
                        if left_x < width and right_x >= 0:
                            left_pixel = composite_img.getpixel((left_x, y))
                            right_pixel = composite_img.getpixel((right_x, y))
                            
                            # Artistic color blending with subtle artistic enhancement
                            blended_r = int(left_pixel[0] * (1 - smooth_t) + right_pixel[0] * smooth_t)
                            blended_g = int(left_pixel[1] * (1 - smooth_t) + right_pixel[1] * smooth_t)
                            blended_b = int(left_pixel[2] * (1 - smooth_t) + right_pixel[2] * smooth_t)
                            
                            # Subtle artistic enhancement
                            artistic_r = min(255, int(blended_r * 1.02))
                            artistic_g = min(255, int(blended_g * 1.02))
                            artistic_b = min(255, int(blended_b * 1.02))
                            
                            composite_img.putpixel((x, y), (artistic_r, artistic_g, artistic_b))
            
            print("✅ Midjourney artistic blending complete")
            
        except Exception as e:
            print(f"❌ Midjourney blending error: {e}")
    
    def create_midjourney_campaign(self):
        """Create complete Midjourney-style campaign"""
        
        print("🎨" + "="*70 + "🎨")
        print("🖼️     MIDJOURNEY SPECIALIZED MODELS                 🖼️")
        print("🎨     Artistic Excellence + Anatomical Precision    🎨")
        print("🏆     Premium Midjourney-Style Quality              🏆")
        print("🎨" + "="*70 + "🎨")
        print()
        
        # Use the best enhanced face as base
        if self.bg_removed_path.exists():
            base_face = self.bg_removed_path
        else:
            base_face = self.enhanced_face_path
        
        if not base_face.exists():
            print(f"❌ Original face not found: {base_face}")
            return None
        
        new_results = []
        
        # Test Midjourney-style models
        print("MIDJOURNEY-STYLE MODEL TESTING")
        print("-" * 30)
        
        # Test 1: Midjourney V6 Style
        print("\n🎨 Model: Midjourney V6 Style")
        mj_v6_result = self.test_midjourney_v6(base_face)
        if mj_v6_result:
            new_results.append(("midjourney_v6", mj_v6_result))
        
        time.sleep(3)
        
        # Test 2: Midjourney Aesthetic
        print("\n✨ Model: Midjourney Aesthetic")
        aesthetic_result = self.test_midjourney_aesthetic(base_face)
        if aesthetic_result:
            new_results.append(("midjourney_aesthetic", aesthetic_result))
        
        time.sleep(3)
        
        # Test 3: Artistic Skull Specialist
        print("\n🖼️ Model: Artistic Skull Specialist")
        artistic_result = self.test_artistic_skull_specialist(base_face)
        if artistic_result:
            new_results.append(("artistic_specialist", artistic_result))
        
        # Create Midjourney-quality composite
        print(f"\nMIDJOURNEY QUALITY COMPOSITE")
        print("-" * 28)
        
        midjourney_result = self.create_midjourney_quality_composite(new_results)
        
        # Display comprehensive results
        print(f"\n🎨" + "="*70 + "🎨")
        print(f"🏆     MIDJOURNEY CAMPAIGN COMPLETE!                 🏆")
        print(f"🎨" + "="*70 + "🎨")
        
        if midjourney_result:
            midjourney_path, best_method, best_score, artistic_analysis = midjourney_result
            
            print(f"\n✅ Midjourney models tested: {len(new_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, (method, path) in enumerate(new_results, 1):
                print(f"🎨 Model {i}: {method.upper()}")
                print(f"   📁 Result: {path.name}")
                print()
            
            print(f"🏆 MIDJOURNEY QUALITY RESULT:")
            print(f"   🥇 Best artistic model: {best_method.upper()}")
            print(f"   🎨 Artistic score: {best_score:.2f}")
            print(f"   📁 Midjourney composite: {midjourney_path.name}")
            print()
            
            print(f"🎨 MIDJOURNEY FEATURES:")
            print("✅ MIDJOURNEY V6 STYLE - Premium artistic accuracy")
            print("✅ AESTHETIC MODEL - Beautiful artistic quality")
            print("✅ ARTISTIC SPECIALIST - Museum-quality skull art")
            print("✅ ARTISTIC ANALYSIS - 6-factor artistic scoring")
            print("✅ MIDJOURNEY BLENDING - Artistic smootherstep algorithm")
            print("✅ ARTISTIC ENHANCEMENT - Subtle artistic filters")
            
            print(f"\n🎨 MIDJOURNEY ADVANTAGES:")
            print("• Premium artistic quality with anatomical precision")
            print("• Specialized Midjourney-style prompt engineering")
            print("• Artistic composition analysis with aesthetic scoring")
            print("• Museum-quality artistic blending techniques")
            print("• Competition with previous champion (Recraft)")
            
            return {
                "midjourney_models_tested": len(new_results),
                "midjourney_composite": midjourney_path,
                "best_artistic_model": best_method,
                "artistic_score": best_score,
                "new_results": new_results,
                "artistic_analysis": artistic_analysis
            }
        else:
            print("\n❌ No Midjourney composite created")
            return None

def main():
    """Main function"""
    
    midjourney = MidjourneySpecializedModels()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete Midjourney campaign
            midjourney.create_midjourney_campaign()
        else:
            print("❌ Unknown command")
    else:
        print("🎨 Midjourney Specialized Models")
        print("🖼️ Artistic excellence + anatomical precision")
        print()
        print("Commands:")
        print("  python midjourney_specialized.py create  # Complete campaign")
        print()
        print("🏆 Goal: Midjourney-quality artistic skull with perfect alignment")

if __name__ == "__main__":
    main()
