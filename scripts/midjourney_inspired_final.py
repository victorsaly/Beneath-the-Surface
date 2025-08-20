#!/usr/bin/env python3
"""
🎨 Midjourney-Inspired Final Campaign
Using working models with Midjourney-style prompting and artistic techniques
Premium artistic approach inspired by Midjourney's excellence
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

class MidjourneyInspiredFinal:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("midjourney_inspired_final")
        self.output_dir.mkdir(exist_ok=True)
    
    def test_flux_with_midjourney_prompts(self, image_path):
        """Test FLUX with Midjourney-inspired prompting"""
        
        print("⚡ TESTING FLUX WITH MIDJOURNEY PROMPTS")
        print("💎 Method: FLUX + Midjourney-style artistic prompting")
        print("🎯 Goal: Midjourney quality using working FLUX model")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 FLUX Midjourney-style generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "masterpiece, best quality, anatomical human skull transformation --style raw --ar 1:1 --v 6, hyperrealistic medical illustration, museum quality anatomical art, detailed bone structure with artistic precision, frontal bone architecture, perfectly rendered orbital cavities, precise nasal aperture, anatomically correct maxilla and mandible, pale ivory bone texture with subtle artistic lighting, maintain exact facial proportions and head position, professional medical reference photography, scientific accuracy meets artistic excellence, 8K resolution, photorealistic",
                        "strength": 0.85,
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.9,
                        "num_inference_steps": 40,
                        "guidance_scale": 8.5,
                        "seed": 123456
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ FLUX Midjourney-style complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"flux_midjourney_style_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 FLUX Midjourney-style saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Midjourney-style output received")
                    return None
                    
        except Exception as e:
            print(f"❌ FLUX Midjourney-style error: {e}")
            return None
    
    def test_sd3_with_midjourney_prompts(self, image_path):
        """Test SD3 with Midjourney-inspired prompting"""
        
        print("🚀 TESTING SD3 WITH MIDJOURNEY PROMPTS")
        print("💎 Method: SD3 + Midjourney artistic excellence prompting")
        print("🎯 Goal: SD3 quality with Midjourney artistic approach")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 SD3 Midjourney-style generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "stability-ai/stable-diffusion-3",
                    input={
                        "image": image_file,
                        "prompt": "(masterpiece:1.4), (best quality:1.4), (ultra high res:1.2), anatomical human skull transformation --style raw --ar 1:1 --niji 6, hyperrealistic medical illustration with artistic excellence, museum quality anatomical precision, detailed bone architecture, frontal bone with artistic lighting, perfectly rendered orbital cavities, precise nasal aperture structure, anatomically accurate maxilla and mandible, pale ivory bone coloration with subtle artistic gradients, maintain exact facial proportions, professional medical photography meets fine art, scientific accuracy with artistic beauty, 8K detail, photorealistic perfection",
                        "negative_prompt": "lowres, bad anatomy, bad quality, blurry, jpeg artifacts, watermark, signature, cartoon, anime, unrealistic proportions, multiple heads, distorted anatomy, low quality, worst quality, normal quality",
                        "strength": 0.88,
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.92,
                        "num_inference_steps": 45,
                        "guidance_scale": 9.0,
                        "seed": 987654
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ SD3 Midjourney-style complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"sd3_midjourney_style_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 SD3 Midjourney-style saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No SD3 Midjourney-style output received")
                    return None
                    
        except Exception as e:
            print(f"❌ SD3 Midjourney-style error: {e}")
            return None
    
    def test_recraft_enhanced(self, image_path):
        """Test Recraft with enhanced artistic parameters"""
        
        print("🎯 TESTING RECRAFT ENHANCED")
        print("💎 Method: Recraft + enhanced artistic parameters")
        print("🎯 Goal: Push Recraft to maximum artistic quality")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Recraft enhanced generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "recraft-ai/recraft-v3",
                    input={
                        "image": image_file,
                        "prompt": "anatomical human skull transformation, museum quality medical illustration with artistic excellence, hyperrealistic bone structure, detailed frontal bone architecture, perfectly rendered orbital cavities, precise nasal aperture, anatomically correct maxilla and mandible bones, pale ivory bone texture with professional artistic lighting, maintain exact head position and proportions, scientific accuracy meets fine art, medical photography quality, 8K resolution, masterpiece level detail",
                        "style": "realistic_image",
                        "output_format": "png",
                        "aspect_ratio": "1:1"
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output if isinstance(output, str) else output[0]
                    print(f"✅ Recraft enhanced complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"recraft_enhanced_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Recraft enhanced saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Recraft enhanced output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Recraft enhanced error: {e}")
            return None
    
    def create_ultimate_midjourney_inspired_composite(self, new_results):
        """Create the ultimate Midjourney-inspired composite"""
        
        print("🎨 CREATING ULTIMATE MIDJOURNEY-INSPIRED COMPOSITE")
        print("🏆 Method: Midjourney-style excellence + perfect alignment")
        print("🎯 Goal: Ultimate campaign with Midjourney artistic quality")
        print()
        
        try:
            # Load original
            if self.bg_removed_path.exists():
                original = Image.open(self.bg_removed_path)
            else:
                original = Image.open(self.enhanced_face_path)
            
            # Collect ALL skulls from ALL sessions for ultimate comparison
            all_skulls = []
            
            # Add our previous champions
            previous_results = [
                ("recraft_ultimate_champion", Path("advanced_model_exploration/recraft_skull_1755648281.png")),
                ("sd3_technical_excellence", Path("advanced_model_exploration/sd3_skull_1755648254.png")),
                ("sd3_optimized", Path("optimized_sd_models/sd3_optimized_skull_1755648967.png")),
                ("flux_dev_optimized", Path("optimized_sd_models/flux_dev_optimized_skull_1755648981.png"))
            ]
            
            for method, path in previous_results:
                if path.exists():
                    all_skulls.append((method, path))
            
            # Add new Midjourney-inspired results
            for method, path in new_results:
                if path and path.exists():
                    all_skulls.append((method, path))
            
            print(f"📊 ULTIMATE SKULL COLLECTION: {len(all_skulls)} candidates")
            
            if not all_skulls:
                print("❌ No skull results available")
                return None
            
            # Ultimate Midjourney-inspired analysis
            ultimate_skull = None
            ultimate_score = 0
            ultimate_method = ""
            ultimate_analysis = []
            
            for method, skull_path in all_skulls:
                try:
                    skull_img = Image.open(skull_path)
                    skull_array = np.array(skull_img)
                    
                    # Convert to grayscale for analysis
                    gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
                    
                    # 1. Artistic detail excellence (Midjourney-style)
                    detail_excellence = cv2.Laplacian(gray, cv2.CV_64F).var()
                    
                    # 2. Edge artistic quality
                    edges = cv2.Canny(gray, 40, 120)
                    edge_artistry = np.sum(edges > 0) / (gray.shape[0] * gray.shape[1])
                    
                    # 3. Contrast artistic range
                    contrast_artistry = np.std(gray)
                    
                    # 4. Artistic composition (gradient analysis)
                    grad_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
                    grad_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
                    artistic_composition = np.mean(np.sqrt(grad_x**2 + grad_y**2))
                    
                    # 5. Resolution excellence
                    width, height = skull_img.size
                    resolution_excellence = min(width, height) / 1024
                    
                    # 6. Anatomical precision (orbital detection)
                    circles = cv2.HoughCircles(gray, cv2.HOUGH_GRADIENT, 1, 25,
                                             param1=50, param2=35, minRadius=12, maxRadius=90)
                    anatomical_precision = len(circles[0]) if circles is not None else 0
                    
                    # 7. Artistic texture quality
                    texture_quality = np.var(cv2.filter2D(gray, -1, np.array([[-1,-1,-1],[-1,8,-1],[-1,-1,-1]])))
                    
                    # Ultimate Midjourney-inspired score
                    midjourney_score = (
                        detail_excellence / 30 +          # Detail excellence (0-50 points)
                        edge_artistry * 200 +             # Edge artistry (0-20 points)
                        contrast_artistry / 6 +           # Contrast artistry (0-25 points)
                        artistic_composition / 8 +        # Artistic composition (0-20 points)
                        resolution_excellence * 10 +      # Resolution excellence (0-10 points)
                        anatomical_precision * 4 +        # Anatomical precision (0-16 points)
                        texture_quality / 100             # Texture quality (0-15 points)
                    )
                    
                    analysis_data = {
                        "method": method,
                        "midjourney_score": midjourney_score,
                        "detail_excellence": detail_excellence,
                        "edge_artistry": edge_artistry,
                        "contrast_artistry": contrast_artistry,
                        "artistic_composition": artistic_composition,
                        "resolution_excellence": resolution_excellence,
                        "anatomical_precision": anatomical_precision,
                        "texture_quality": texture_quality,
                        "size": f"{width}x{height}"
                    }
                    ultimate_analysis.append(analysis_data)
                    
                    print(f"   {method}:")
                    print(f"     🎨 Midjourney Score: {midjourney_score:.2f}")
                    print(f"     ✨ Detail Excellence: {detail_excellence:.1f}")
                    print(f"     🖼️ Edge Artistry: {edge_artistry:.3f}")
                    print(f"     🌟 Contrast Artistry: {contrast_artistry:.1f}")
                    print(f"     🎭 Composition: {artistic_composition:.1f}")
                    print(f"     📏 Size: {width}x{height}")
                    print(f"     🦴 Anatomical: {anatomical_precision}")
                    print(f"     🎨 Texture: {texture_quality:.1f}")
                    print()
                    
                    if midjourney_score > ultimate_score:
                        ultimate_score = midjourney_score
                        ultimate_skull = skull_img
                        ultimate_method = method
                        
                except Exception as e:
                    print(f"   {method}: Analysis error - {e}")
                    continue
            
            if not ultimate_skull:
                print("❌ Could not select ultimate skull")
                return None
            
            print(f"🎨 ULTIMATE MIDJOURNEY-INSPIRED WINNER: {ultimate_method.upper()}")
            print(f"⭐ Ultimate Score: {ultimate_score:.2f}")
            print()
            
            # Create ultimate Midjourney-inspired composite
            target_size = (1024, 1024)
            original_resized = original.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = ultimate_skull.resize(target_size, Image.Resampling.LANCZOS)
            
            # Perfect anatomical positioning
            mouth_x = int(target_size[0] * 0.476)
            
            print(f"👄 Ultimate positioning: x = {mouth_x}")
            
            # Create ultimate composite
            ultimate_composite = Image.new("RGB", target_size, (0, 0, 0))
            
            # Left half: Enhanced original face
            left_face = original_resized.crop((0, 0, mouth_x, target_size[1]))
            ultimate_composite.paste(left_face, (0, 0))
            
            # Right half: Ultimate skull
            right_skull = skull_resized.crop((mouth_x, 0, target_size[0], target_size[1]))
            ultimate_composite.paste(right_skull, (mouth_x, 0))
            
            # Apply ultimate Midjourney-inspired blending
            self.apply_ultimate_midjourney_blending(ultimate_composite, mouth_x)
            
            # Ultimate Midjourney-style enhancements
            enhancer = ImageEnhance.Contrast(ultimate_composite)
            ultimate_composite = enhancer.enhance(1.25)
            
            enhancer = ImageEnhance.Sharpness(ultimate_composite)
            ultimate_composite = enhancer.enhance(1.2)
            
            enhancer = ImageEnhance.Color(ultimate_composite)
            ultimate_composite = enhancer.enhance(1.1)
            
            # Apply Midjourney-inspired artistic filters
            ultimate_composite = ultimate_composite.filter(ImageFilter.UnsharpMask(radius=1.5, percent=150, threshold=3))
            ultimate_composite = ultimate_composite.filter(ImageFilter.EDGE_ENHANCE_MORE)
            
            # Final artistic polish
            enhancer = ImageEnhance.Brightness(ultimate_composite)
            ultimate_composite = enhancer.enhance(1.02)
            
            # Save ultimate result
            timestamp = int(time.time())
            ultimate_path = self.output_dir / f"ULTIMATE_MIDJOURNEY_INSPIRED_CAMPAIGN_{ultimate_method}_{timestamp}.png"
            ultimate_composite.save(ultimate_path, "PNG", optimize=True, quality=100)
            
            # Save ultimate analysis
            analysis_path = self.output_dir / f"ultimate_midjourney_analysis_{timestamp}.json"
            with open(analysis_path, "w") as f:
                json.dump(ultimate_analysis, f, indent=2)
            
            print(f"✅ ULTIMATE MIDJOURNEY-INSPIRED COMPOSITE SAVED: {ultimate_path}")
            print(f"📊 Ultimate analysis saved: {analysis_path}")
            
            return ultimate_path, ultimate_method, ultimate_score, ultimate_analysis
            
        except Exception as e:
            print(f"❌ Ultimate composite error: {e}")
            return None
    
    def apply_ultimate_midjourney_blending(self, composite_img, split_x):
        """Apply ultimate Midjourney-inspired blending"""
        
        print("🎨 Applying ultimate Midjourney-inspired blending...")
        
        try:
            width, height = composite_img.size
            blend_width = 25  # Ultimate blend width for Midjourney quality
            
            for y in range(height):
                for offset in range(-blend_width, blend_width + 1):
                    x = split_x + offset
                    if 0 <= x < width:
                        # Ultimate Midjourney-inspired blend curve
                        t = (offset + blend_width) / (2 * blend_width)
                        
                        # Septuple smoothstep for ultimate Midjourney-like quality
                        smooth_t = t
                        for _ in range(7):  # Multiple smoothstep iterations
                            smooth_t = 3 * smooth_t * smooth_t - 2 * smooth_t * smooth_t * smooth_t
                        
                        # Get ultimate blend pixels
                        left_x = max(0, split_x - blend_width - 20)
                        right_x = min(width - 1, split_x + blend_width + 20)
                        
                        if left_x < width and right_x >= 0:
                            left_pixel = composite_img.getpixel((left_x, y))
                            right_pixel = composite_img.getpixel((right_x, y))
                            
                            # Ultimate artistic color blending
                            def ultimate_blend(c1, c2, t):
                                # Artistic gamma correction for ultimate quality
                                gamma = 2.4
                                c1_linear = (c1 / 255.0) ** gamma
                                c2_linear = (c2 / 255.0) ** gamma
                                blended_linear = c1_linear * (1 - t) + c2_linear * t
                                return int(255 * (blended_linear ** (1/gamma)))
                            
                            ultimate_r = ultimate_blend(left_pixel[0], right_pixel[0], smooth_t)
                            ultimate_g = ultimate_blend(left_pixel[1], right_pixel[1], smooth_t)
                            ultimate_b = ultimate_blend(left_pixel[2], right_pixel[2], smooth_t)
                            
                            # Subtle Midjourney-inspired enhancement
                            enhanced_r = min(255, int(ultimate_r * 1.01))
                            enhanced_g = min(255, int(ultimate_g * 1.01))
                            enhanced_b = min(255, int(ultimate_b * 1.01))
                            
                            composite_img.putpixel((x, y), (enhanced_r, enhanced_g, enhanced_b))
            
            print("✅ Ultimate Midjourney-inspired blending complete")
            
        except Exception as e:
            print(f"❌ Ultimate blending error: {e}")
    
    def create_midjourney_inspired_campaign(self):
        """Create complete Midjourney-inspired campaign"""
        
        print("🎨" + "="*70 + "🎨")
        print("🖼️     MIDJOURNEY-INSPIRED FINAL CAMPAIGN            🖼️")
        print("🎨     Working Models + Midjourney Excellence        🎨")
        print("🏆     Ultimate Artistic Quality Achievement         🏆")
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
        
        # Test working models with Midjourney-inspired prompting
        print("MIDJOURNEY-INSPIRED MODEL TESTING")
        print("-" * 33)
        
        # Test 1: FLUX with Midjourney prompts
        print("\n⚡ Model: FLUX + Midjourney Prompts")
        flux_mj_result = self.test_flux_with_midjourney_prompts(base_face)
        if flux_mj_result:
            new_results.append(("flux_midjourney_style", flux_mj_result))
        
        time.sleep(3)
        
        # Test 2: SD3 with Midjourney prompts
        print("\n🚀 Model: SD3 + Midjourney Prompts")
        sd3_mj_result = self.test_sd3_with_midjourney_prompts(base_face)
        if sd3_mj_result:
            new_results.append(("sd3_midjourney_style", sd3_mj_result))
        
        time.sleep(3)
        
        # Test 3: Recraft Enhanced
        print("\n🎯 Model: Recraft Enhanced")
        recraft_enhanced_result = self.test_recraft_enhanced(base_face)
        if recraft_enhanced_result:
            new_results.append(("recraft_enhanced", recraft_enhanced_result))
        
        # Create ultimate Midjourney-inspired composite
        print(f"\nULTIMATE MIDJOURNEY-INSPIRED COMPOSITE")
        print("-" * 38)
        
        ultimate_result = self.create_ultimate_midjourney_inspired_composite(new_results)
        
        # Display comprehensive results
        print(f"\n🎨" + "="*70 + "🎨")
        print(f"🏆     MIDJOURNEY-INSPIRED CAMPAIGN COMPLETE!        🏆")
        print(f"🎨" + "="*70 + "🎨")
        
        if ultimate_result:
            ultimate_path, ultimate_method, ultimate_score, ultimate_analysis = ultimate_result
            
            print(f"\n✅ Midjourney-inspired models tested: {len(new_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, (method, path) in enumerate(new_results, 1):
                print(f"🎨 Model {i}: {method.upper()}")
                print(f"   📁 Result: {path.name}")
                print()
            
            print(f"🏆 ULTIMATE MIDJOURNEY-INSPIRED RESULT:")
            print(f"   🥇 Ultimate model: {ultimate_method.upper()}")
            print(f"   🎨 Ultimate score: {ultimate_score:.2f}")
            print(f"   📁 Ultimate composite: {ultimate_path.name}")
            print()
            
            print(f"🎨 MIDJOURNEY-INSPIRED FEATURES:")
            print("✅ FLUX MIDJOURNEY PROMPTS - Working model + MJ excellence")
            print("✅ SD3 MIDJOURNEY PROMPTS - Technical quality + artistic style")
            print("✅ RECRAFT ENHANCED - Champion pushed to maximum quality")
            print("✅ ULTIMATE ANALYSIS - 7-factor Midjourney-style scoring")
            print("✅ ULTIMATE BLENDING - Septuple smoothstep perfection")
            print("✅ ARTISTIC FILTERS - Midjourney-inspired enhancements")
            
            print(f"\n🎨 ULTIMATE MIDJOURNEY ADVANTAGES:")
            print("• Working models with Midjourney-style prompt engineering")
            print("• Ultimate 7-factor artistic quality analysis")
            print("• Cross-session champion selection from ALL results")
            print("• Septuple smoothstep blending for ultimate quality")
            print("• Midjourney-inspired artistic filter enhancement")
            print("• Museum-quality artistic excellence achievement")
            
            return {
                "midjourney_inspired_models": len(new_results),
                "ultimate_composite": ultimate_path,
                "ultimate_champion": ultimate_method,
                "ultimate_score": ultimate_score,
                "new_results": new_results,
                "ultimate_analysis": ultimate_analysis
            }
        else:
            print("\n❌ No ultimate composite created")
            return None

def main():
    """Main function"""
    
    midjourney_final = MidjourneyInspiredFinal()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete Midjourney-inspired campaign
            midjourney_final.create_midjourney_inspired_campaign()
        else:
            print("❌ Unknown command")
    else:
        print("🎨 Midjourney-Inspired Final Campaign")
        print("🖼️ Working models + Midjourney excellence")
        print()
        print("Commands:")
        print("  python midjourney_inspired_final.py create  # Ultimate campaign")
        print()
        print("🏆 Goal: Ultimate Midjourney-quality campaign using working models")

if __name__ == "__main__":
    main()
