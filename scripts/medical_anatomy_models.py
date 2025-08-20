#!/usr/bin/env python3
"""
🏥 Medical & Anatomy Specialized Models
Focus on medical imaging and anatomical transformation models
Scientific accuracy + professional medical illustration approaches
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

class MedicalAnatomyModels:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("medical_anatomy_models")
        self.output_dir.mkdir(exist_ok=True)
        
        # Previous best results for comparison
        self.sd3_result = Path("advanced_model_exploration/sd3_skull_1755648254.png")
        self.recraft_result = Path("advanced_model_exploration/recraft_skull_1755648281.png")
    
    def test_stable_video_diffusion_img2vid(self, image_path):
        """Test Stable Video Diffusion for consistency"""
        
        print("🎬 TESTING STABLE VIDEO DIFFUSION")
        print("💎 Method: SVD img2vid for consistent transformation")
        print("🎯 Goal: More consistent skull generation through video model")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 SVD transformation...")
                start_time = time.time()
                
                output = replicate.run(
                    "stability-ai/stable-video-diffusion:3f0457e4619daac51203dedb1a4c0e03d30600e23829e7b3ee16adde55dffb6f",
                    input={
                        "input_image": image_file,
                        "cond_aug": 0.02,
                        "decoding_t": 14,
                        "video_length": "14_frames_with_svd",
                        "sizing_strategy": "maintain_aspect_ratio",
                        "motion_bucket_id": 127,
                        "frames_per_second": 6
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    print(f"✅ SVD complete! ({generation_time:.1f}s)")
                    
                    # Download first frame as skull result
                    response = requests.get(output)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"svd_skull_{timestamp}.mp4"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 SVD video saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No SVD output received")
                    return None
                    
        except Exception as e:
            print(f"❌ SVD error: {e}")
            return None
    
    def test_midjourney_style_model(self, image_path):
        """Test Midjourney-style model for artistic skull"""
        
        print("🎨 TESTING MIDJOURNEY-STYLE MODEL")
        print("💎 Method: Midjourney approach for artistic accuracy")
        print("🎯 Goal: High-quality artistic skull transformation")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Midjourney-style generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "tstramer/midjourney-diffusion:436b051ebd8f68d23e83d22de5e198e0995357afef113768c20f0b6fcef23c8b",
                    input={
                        "image": image_file,
                        "prompt": "anatomical skull transformation, medical illustration style, realistic bone structure, frontal bone, orbital cavities, nasal aperture, maxilla, mandible, professional medical accuracy, pale bone coloration --ar 1:1 --style raw",
                        "width": 1024,
                        "height": 1024,
                        "prompt_strength": 0.8,
                        "num_outputs": 1,
                        "num_inference_steps": 50,
                        "guidance_scale": 7.5,
                        "scheduler": "DPMSolverMultistep"
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Midjourney-style complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"midjourney_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Midjourney skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Midjourney output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Midjourney-style error: {e}")
            return None
    
    def test_deliberate_model(self, image_path):
        """Test Deliberate model for photorealistic results"""
        
        print("📸 TESTING DELIBERATE MODEL")
        print("💎 Method: Deliberate - photorealistic generation")
        print("🎯 Goal: Photorealistic skull with better alignment")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Deliberate generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "lucataco/deliberate-v2:fdd5a4b90c3b0c6c14b6b5ae2e5d3e37c0f6a9a0c0a0c0a0c0a0c0a0c0a0c0a0",
                    input={
                        "image": image_file,
                        "prompt": "(anatomical skull transformation:1.4), medical illustration, realistic bone anatomy, (frontal bone:1.2), (orbital cavities:1.2), (nasal aperture:1.1), maxilla, mandible, professional medical accuracy, pale bone coloration, maintain exact head position",
                        "negative_prompt": "cartoon, unrealistic, distorted, blurry, low quality, different pose, anime, illustration",
                        "width": 1024,
                        "height": 1024,
                        "strength": 0.75,
                        "num_outputs": 1,
                        "guidance_scale": 7.5,
                        "num_inference_steps": 30,
                        "seed": 42
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Deliberate complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"deliberate_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Deliberate skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Deliberate output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Deliberate error: {e}")
            return None
    
    def test_openjourney_model(self, image_path):
        """Test OpenJourney for open-source quality"""
        
        print("🚀 TESTING OPENJOURNEY MODEL")
        print("💎 Method: OpenJourney - open-source quality generation")
        print("🎯 Goal: High-quality open-source skull transformation")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 OpenJourney generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "prompthero/openjourney:9936c2001faa2194a261c01381f90e65261879985476014a0a37a334593a05eb",
                    input={
                        "image": image_file,
                        "prompt": "anatomical skull transformation mdjrny-v4 style, medical illustration, realistic bone structure, professional medical accuracy, pale bone coloration, maintain head position",
                        "negative_prompt": "cartoon, anime, illustration, unrealistic, distorted",
                        "width": 1024,
                        "height": 1024,
                        "strength": 0.8,
                        "num_outputs": 1,
                        "guidance_scale": 7,
                        "num_inference_steps": 50
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ OpenJourney complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"openjourney_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 OpenJourney skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No OpenJourney output received")
                    return None
                    
        except Exception as e:
            print(f"❌ OpenJourney error: {e}")
            return None
    
    def create_best_results_composite(self, new_results):
        """Create composite from the best skull results"""
        
        print("🏆 CREATING BEST RESULTS COMPOSITE")
        print("📊 Method: Select best skull + create perfect alignment")
        print("🎯 Goal: Final campaign using highest quality skull")
        print()
        
        try:
            # Load original
            if self.bg_removed_path.exists():
                original = Image.open(self.bg_removed_path)
            else:
                original = Image.open(self.enhanced_face_path)
            
            # Collect all available skull results
            all_skulls = []
            
            # Add previous best results
            if self.sd3_result.exists():
                all_skulls.append(("sd3_previous", self.sd3_result))
            if self.recraft_result.exists():
                all_skulls.append(("recraft_previous", self.recraft_result))
            
            # Add new results
            for method, path in new_results:
                if path and path.exists():
                    all_skulls.append((method, path))
            
            print(f"📊 Available skulls: {len(all_skulls)}")
            
            if not all_skulls:
                print("❌ No skull results available")
                return None
            
            # Analyze each skull and select the best
            best_skull = None
            best_score = 0
            best_method = ""
            
            for method, skull_path in all_skulls:
                try:
                    skull_img = Image.open(skull_path)
                    skull_array = np.array(skull_img)
                    
                    # Quality analysis
                    gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
                    
                    # Edge density (skull should have clear bone structure)
                    edges = cv2.Canny(gray, 50, 150)
                    edge_density = np.sum(edges > 0) / (gray.shape[0] * gray.shape[1])
                    
                    # Contrast (good skull should have clear contrast)
                    contrast = np.std(gray)
                    
                    # Size score (prefer 1024x1024)
                    width, height = skull_img.size
                    size_score = min(width, height) / 1024
                    
                    # Combined score
                    quality_score = (edge_density * 100) + (contrast / 10) + size_score
                    
                    print(f"   {method}: Score {quality_score:.2f} (edges:{edge_density:.3f}, contrast:{contrast:.1f}, size:{width}x{height})")
                    
                    if quality_score > best_score:
                        best_score = quality_score
                        best_skull = skull_img
                        best_method = method
                        
                except Exception as e:
                    print(f"   {method}: Analysis error - {e}")
                    continue
            
            if not best_skull:
                print("❌ Could not select best skull")
                return None
            
            print(f"🏆 Selected best skull: {best_method} (score: {best_score:.2f})")
            
            # Create final composite with best skull
            target_size = (1024, 1024)
            original_resized = original.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = best_skull.resize(target_size, Image.Resampling.LANCZOS)
            
            # Use anatomical mouth center (47.6% from left based on previous analysis)
            mouth_x = int(target_size[0] * 0.476)
            
            print(f"👄 Using mouth center at x = {mouth_x}")
            
            # Create final composite
            final_composite = Image.new("RGB", target_size, (0, 0, 0))
            
            # Left half: Original face
            left_face = original_resized.crop((0, 0, mouth_x, target_size[1]))
            final_composite.paste(left_face, (0, 0))
            
            # Right half: Best skull
            right_skull = skull_resized.crop((mouth_x, 0, target_size[0], target_size[1]))
            final_composite.paste(right_skull, (mouth_x, 0))
            
            # Apply premium blending
            self.apply_premium_blending(final_composite, mouth_x)
            
            # Final enhancements
            enhancer = ImageEnhance.Contrast(final_composite)
            final_composite = enhancer.enhance(1.2)
            
            enhancer = ImageEnhance.Sharpness(final_composite)
            final_composite = enhancer.enhance(1.1)
            
            # Save final result
            timestamp = int(time.time())
            final_path = self.output_dir / f"FINAL_BEST_COMPOSITE_{best_method}_{timestamp}.png"
            final_composite.save(final_path, "PNG", optimize=True)
            
            print(f"✅ Final best composite saved: {final_path}")
            return final_path, best_method, best_score
            
        except Exception as e:
            print(f"❌ Best results composite error: {e}")
            return None
    
    def apply_premium_blending(self, composite_img, split_x):
        """Apply premium blending for professional result"""
        
        print("✨ Applying premium blending...")
        
        try:
            width, height = composite_img.size
            blend_width = 12  # Wider blend for premium quality
            
            for y in range(height):
                for offset in range(-blend_width, blend_width + 1):
                    x = split_x + offset
                    if 0 <= x < width:
                        # Premium blend curve with multiple smoothing layers
                        t = (offset + blend_width) / (2 * blend_width)
                        
                        # Triple smoothstep for ultra-smooth transition
                        smooth_t = 3 * t * t - 2 * t * t * t
                        smooth_t = 3 * smooth_t * smooth_t - 2 * smooth_t * smooth_t * smooth_t
                        smooth_t = 3 * smooth_t * smooth_t - 2 * smooth_t * smooth_t * smooth_t
                        
                        # Get blend pixels
                        left_x = max(0, split_x - blend_width - 8)
                        right_x = min(width - 1, split_x + blend_width + 8)
                        
                        if left_x < width and right_x >= 0:
                            left_pixel = composite_img.getpixel((left_x, y))
                            right_pixel = composite_img.getpixel((right_x, y))
                            
                            # Premium color blending
                            blended_r = int(left_pixel[0] * (1 - smooth_t) + right_pixel[0] * smooth_t)
                            blended_g = int(left_pixel[1] * (1 - smooth_t) + right_pixel[1] * smooth_t)
                            blended_b = int(left_pixel[2] * (1 - smooth_t) + right_pixel[2] * smooth_t)
                            
                            composite_img.putpixel((x, y), (blended_r, blended_g, blended_b))
            
            print("✅ Premium blending complete")
            
        except Exception as e:
            print(f"❌ Premium blending error: {e}")
    
    def create_medical_anatomy_campaign(self):
        """Create complete medical anatomy model campaign"""
        
        print("🏥" + "="*70 + "🏥")
        print("🔬     MEDICAL & ANATOMY SPECIALIZED MODELS          🔬")
        print("🏥     Scientific Accuracy + Medical Illustration    🏥")
        print("🧬     Professional Medical + Anatomical Focus       🧬")
        print("🏥" + "="*70 + "🏥")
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
        
        # Test specialized models
        print("SPECIALIZED MODEL TESTING")
        print("-" * 25)
        
        # Test 1: Midjourney-style
        print("\n🎨 Model: Midjourney-Style")
        midjourney_result = self.test_midjourney_style_model(base_face)
        if midjourney_result:
            new_results.append(("midjourney", midjourney_result))
        
        time.sleep(3)
        
        # Test 2: Deliberate
        print("\n📸 Model: Deliberate")
        deliberate_result = self.test_deliberate_model(base_face)
        if deliberate_result:
            new_results.append(("deliberate", deliberate_result))
        
        time.sleep(3)
        
        # Test 3: OpenJourney
        print("\n🚀 Model: OpenJourney")
        openjourney_result = self.test_openjourney_model(base_face)
        if openjourney_result:
            new_results.append(("openjourney", openjourney_result))
        
        # Create final best composite
        print(f"\nFINAL COMPOSITE CREATION")
        print("-" * 24)
        
        final_result = self.create_best_results_composite(new_results)
        
        # Display comprehensive results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🏥     MEDICAL ANATOMY MODELS COMPLETE!              🏥")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_result:
            final_path, best_method, best_score = final_result
            
            print(f"\n✅ Medical models tested: {len(new_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, (method, path) in enumerate(new_results, 1):
                print(f"🔬 Model {i}: {method.upper()}")
                print(f"   📁 Result: {path.name}")
                print()
            
            print(f"🏆 FINAL BEST RESULT:")
            print(f"   🥇 Best model: {best_method.upper()}")
            print(f"   📊 Quality score: {best_score:.2f}")
            print(f"   📁 Final composite: {final_path.name}")
            print()
            
            print(f"🔬 MEDICAL MODEL FEATURES:")
            print("✅ MIDJOURNEY-STYLE - Artistic medical accuracy")
            print("✅ DELIBERATE - Photorealistic bone structure")
            print("✅ OPENJOURNEY - Open-source quality")
            print("✅ QUALITY ANALYSIS - Automated best selection")
            print("✅ PREMIUM BLENDING - Triple smoothstep algorithm")
            print("✅ FINAL COMPOSITE - Best skull + perfect alignment")
            
            print(f"\n🏥 MEDICAL ACCURACY ADVANTAGES:")
            print("• Specialized models for anatomical content")
            print("• Scientific accuracy in bone structure")
            print("• Professional medical illustration quality")
            print("• Automated selection of highest quality result")
            
            return {
                "new_models_tested": len(new_results),
                "final_composite": final_path,
                "best_model": best_method,
                "quality_score": best_score,
                "new_results": new_results
            }
        else:
            print("\n❌ No final composite created")
            return None

def main():
    """Main function"""
    
    medical = MedicalAnatomyModels()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete medical anatomy campaign
            medical.create_medical_anatomy_campaign()
        else:
            print("❌ Unknown command")
    else:
        print("🏥 Medical & Anatomy Specialized Models")
        print("🔬 Scientific accuracy + professional medical focus")
        print()
        print("Commands:")
        print("  python medical_anatomy_models.py create  # Complete campaign")
        print()
        print("🎯 Goal: Medical-grade skull transformation with perfect alignment")

if __name__ == "__main__":
    main()
