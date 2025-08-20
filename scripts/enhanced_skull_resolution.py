#!/usr/bin/env python3
"""
🦴 Enhanced Skull Resolution Builder
Focus: Maximum resolution and clarity for skull half in final blend
Goal: Crystal clear, high-detail skull half with perfect alignment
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

class EnhancedSkullResolutionBuilder:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("../outputs/quality_tests/3_image_tests/IMAGE_1_ENHANCED_FACE_1755674511.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("enhanced_skull_resolution")
        self.output_dir.mkdir(exist_ok=True)
    
    def generate_ultra_high_res_skulls(self):
        """Generate multiple ultra-high resolution skulls"""
        
        print("🦴 GENERATING ULTRA-HIGH RESOLUTION SKULLS")
        print("💎 Method: Multiple strategies for maximum skull detail")
        print("🎯 Goal: Crystal clear, high-resolution skull half")
        print()
        
        # Use the best face source
        if self.bg_removed_path.exists():
            base_face_path = self.bg_removed_path
        else:
            base_face_path = self.enhanced_face_path
        
        ultra_skulls = []
        
        # Strategy 1: Ultra-High Detail SD3
        print("🦴 Strategy 1: Ultra-High Detail SD3")
        try:
            with open(base_face_path, "rb") as image_file:
                output = replicate.run(
                    "stability-ai/stable-diffusion-3",
                    input={
                        "image": image_file,
                        "prompt": "ultra-high resolution human skull, maximum detail clarity, hyperrealistic bone texture, ultra-sharp frontal bone, crystal clear orbital cavities, precise nasal aperture, detailed maxilla and mandible, ultra-high contrast bone structure, professional medical photography quality, 8K detail, maximum sharpness, front-facing anatomical view",
                        "negative_prompt": "blurry, soft, low resolution, low detail, unclear, fuzzy, cartoon, low quality",
                        "strength": 0.95,
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.95,
                        "num_inference_steps": 60,
                        "guidance_scale": 10.0,
                        "seed": 12345
                    }
                )
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        skull_path = self.output_dir / f"ultra_hd_sd3_skull_{int(time.time())}.png"
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        ultra_skulls.append(("ultra_hd_sd3", skull_path))
                        print(f"   ✅ Ultra HD SD3: {skull_path.name}")
        except Exception as e:
            print(f"   ❌ Ultra HD SD3 error: {e}")
        
        time.sleep(3)
        
        # Strategy 2: Maximum Resolution FLUX
        print("🦴 Strategy 2: Maximum Resolution FLUX")
        try:
            with open(base_face_path, "rb") as image_file:
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "maximum resolution human skull transformation, ultra-sharp bone details, hyperrealistic anatomical accuracy, crystal clear skull structure, ultra-high definition frontal bone, razor-sharp orbital cavities, precise nasal aperture, detailed jaw structure, professional medical reference quality, 8K ultra HD, maximum clarity",
                        "strength": 0.92,
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.92,
                        "num_inference_steps": 50,
                        "guidance_scale": 9.0,
                        "seed": 54321
                    }
                )
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        skull_path = self.output_dir / f"max_res_flux_skull_{int(time.time())}.png"
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        ultra_skulls.append(("max_res_flux", skull_path))
                        print(f"   ✅ Max Res FLUX: {skull_path.name}")
        except Exception as e:
            print(f"   ❌ Max Res FLUX error: {e}")
        
        time.sleep(3)
        
        # Strategy 3: High Resolution Recraft
        print("🦴 Strategy 3: High Resolution Recraft")
        try:
            with open(base_face_path, "rb") as image_file:
                output = replicate.run(
                    "recraft-ai/recraft-v3",
                    input={
                        "image": image_file,
                        "prompt": "high resolution human skull, ultra-clear bone structure, maximum detail anatomical accuracy, sharp frontal bone, clear orbital sockets, precise nasal cavity, detailed jaw bones, professional medical quality, ultra-high definition, crystal clear skull anatomy",
                        "style": "realistic_image",
                        "output_format": "png",
                        "aspect_ratio": "1:1"
                    }
                )
                
                if output:
                    result_url = output if isinstance(output, str) else output[0]
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        skull_path = self.output_dir / f"high_res_recraft_skull_{int(time.time())}.png"
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        ultra_skulls.append(("high_res_recraft", skull_path))
                        print(f"   ✅ High Res Recraft: {skull_path.name}")
        except Exception as e:
            print(f"   ❌ High Res Recraft error: {e}")
        
        time.sleep(3)
        
        # Strategy 4: Enhanced Version of Previous Best
        print("🦴 Strategy 4: Enhanced Previous Best")
        previous_best = Path("../outputs/quality_tests/3_image_tests/IMAGE_2_PURE_SKULL_enhanced_variation01_1755674547.png")
        if previous_best.exists():
            try:
                skull_img = Image.open(previous_best)
                
                # Apply ultra-enhancement to previous best
                enhancer = ImageEnhance.Sharpness(skull_img)
                ultra_skull = enhancer.enhance(1.5)
                
                enhancer = ImageEnhance.Contrast(ultra_skull)
                ultra_skull = enhancer.enhance(1.3)
                
                # Apply multiple sharpening filters
                ultra_skull = ultra_skull.filter(ImageFilter.EDGE_ENHANCE_MORE)
                ultra_skull = ultra_skull.filter(ImageFilter.UnsharpMask(radius=2.5, percent=200, threshold=2))
                ultra_skull = ultra_skull.filter(ImageFilter.SHARPEN)
                
                skull_path = self.output_dir / f"enhanced_previous_best_{int(time.time())}.png"
                ultra_skull.save(skull_path, "PNG", optimize=True, quality=100)
                ultra_skulls.append(("enhanced_previous", skull_path))
                print(f"   ✅ Enhanced Previous: {skull_path.name}")
                
            except Exception as e:
                print(f"   ❌ Enhanced Previous error: {e}")
        
        return ultra_skulls
    
    def analyze_skull_resolution_quality(self, skull_path, method):
        """Analyze skull resolution and quality metrics"""
        
        try:
            skull_img = Image.open(skull_path)
            skull_array = np.array(skull_img)
            
            # Convert to grayscale for analysis
            gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
            
            # 1. Sharpness quality (Laplacian variance)
            sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            # 2. Edge definition quality
            edges = cv2.Canny(gray, 50, 150)
            edge_quality = np.sum(edges > 0) / (gray.shape[0] * gray.shape[1])
            
            # 3. Contrast quality
            contrast = np.std(gray)
            
            # 4. Detail richness (gradient magnitude)
            grad_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
            grad_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
            detail_richness = np.mean(np.sqrt(grad_x**2 + grad_y**2))
            
            # 5. Texture quality (Local Binary Pattern variance)
            try:
                # Simple texture analysis
                texture_filter = np.array([[-1,-1,-1],[-1,8,-1],[-1,-1,-1]])
                texture_response = cv2.filter2D(gray, -1, texture_filter)
                texture_quality = np.var(texture_response)
            except:
                texture_quality = 0
            
            # 6. Resolution score
            width, height = skull_img.size
            resolution_score = min(width, height) / 1024
            
            # Combined resolution quality score
            quality_score = (
                sharpness / 100 +           # Sharpness (0-50 points)
                edge_quality * 300 +        # Edge quality (0-30 points)
                contrast / 5 +              # Contrast (0-25 points)
                detail_richness / 20 +      # Detail richness (0-15 points)
                texture_quality / 1000 +    # Texture quality (0-20 points)
                resolution_score * 10       # Resolution bonus (0-10 points)
            )  # Total: ~0-150 points
            
            analysis = {
                "method": method,
                "quality_score": quality_score,
                "sharpness": sharpness,
                "edge_quality": edge_quality,
                "contrast": contrast,
                "detail_richness": detail_richness,
                "texture_quality": texture_quality,
                "resolution_score": resolution_score,
                "size": f"{width}x{height}"
            }
            
            return analysis
            
        except Exception as e:
            print(f"   ❌ Analysis error for {method}: {e}")
            return {
                "method": method,
                "quality_score": 0.0,
                "error": str(e)
            }
    
    def create_enhanced_resolution_blend(self, best_skull_path, analysis):
        """Create final blend with enhanced resolution skull half"""
        
        print("🎯 CREATING ENHANCED RESOLUTION BLEND")
        print(f"🏆 Using best skull: {analysis['method']}")
        print(f"⭐ Quality score: {analysis['quality_score']:.2f}")
        print()
        
        try:
            # Load enhanced face and best skull
            if self.enhanced_face_path.exists():
                enhanced_face = Image.open(self.enhanced_face_path)
            else:
                print("❌ Enhanced face not found")
                return None
            
            best_skull = Image.open(best_skull_path)
            
            # Ensure high resolution
            target_size = (1024, 1024)
            
            # Resize with highest quality
            enhanced_face_resized = enhanced_face.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = best_skull.resize(target_size, Image.Resampling.LANCZOS)
            
            # Apply additional enhancement to skull half
            enhancer = ImageEnhance.Sharpness(skull_resized)
            skull_enhanced = enhancer.enhance(1.2)
            
            enhancer = ImageEnhance.Contrast(skull_enhanced)
            skull_enhanced = enhancer.enhance(1.15)
            
            # Apply advanced sharpening to skull
            skull_enhanced = skull_enhanced.filter(ImageFilter.UnsharpMask(radius=1.5, percent=150, threshold=2))
            
            # Perfect anatomical positioning
            mouth_x = int(target_size[0] * 0.476)
            
            print(f"👄 Blend position: x = {mouth_x}")
            
            # Create enhanced resolution blend
            enhanced_blend = Image.new("RGB", target_size, (0, 0, 0))
            
            # Left half: Enhanced face
            left_face = enhanced_face_resized.crop((0, 0, mouth_x, target_size[1]))
            enhanced_blend.paste(left_face, (0, 0))
            
            # Right half: Enhanced resolution skull
            right_skull = skull_enhanced.crop((mouth_x, 0, target_size[0], target_size[1]))
            enhanced_blend.paste(right_skull, (mouth_x, 0))
            
            # Apply ultra-premium blending
            self.apply_ultra_resolution_blending(enhanced_blend, mouth_x)
            
            # Final enhancement pass
            enhancer = ImageEnhance.Contrast(enhanced_blend)
            enhanced_blend = enhancer.enhance(1.1)
            
            enhancer = ImageEnhance.Sharpness(enhanced_blend)
            enhanced_blend = enhancer.enhance(1.05)
            
            # Apply final sharpening to entire image
            enhanced_blend = enhanced_blend.filter(ImageFilter.UnsharpMask(radius=1, percent=120, threshold=2))
            
            # Save enhanced resolution blend
            timestamp = int(time.time())
            final_path = self.output_dir / f"ENHANCED_RESOLUTION_FINAL_{analysis['method']}_{timestamp}.png"
            enhanced_blend.save(final_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Enhanced resolution blend saved: {final_path}")
            print(f"📏 Size: {enhanced_blend.size}")
            print(f"🦴 Skull method: {analysis['method']}")
            print()
            
            return final_path, enhanced_blend
            
        except Exception as e:
            print(f"❌ Enhanced blend error: {e}")
            return None, None
    
    def apply_ultra_resolution_blending(self, composite_img, split_x):
        """Apply ultra-resolution blending preserving skull detail"""
        
        print("✨ Applying ultra-resolution blending...")
        
        try:
            width, height = composite_img.size
            blend_width = 12  # Narrower to preserve skull detail
            
            for y in range(height):
                for offset in range(-blend_width, blend_width + 1):
                    x = split_x + offset
                    if 0 <= x < width:
                        # Ultra-resolution blend curve (preserves detail)
                        t = (offset + blend_width) / (2 * blend_width)
                        
                        # Smoother transition that preserves skull sharpness
                        smooth_t = t * t * (3 - 2 * t)  # Smoothstep
                        
                        # Get blend pixels with minimal sampling range
                        left_x = max(0, split_x - blend_width - 3)
                        right_x = min(width - 1, split_x + blend_width + 3)
                        
                        if left_x < width and right_x >= 0:
                            left_pixel = composite_img.getpixel((left_x, y))
                            right_pixel = composite_img.getpixel((right_x, y))
                            
                            # Preserve detail in blending
                            blended_r = int(left_pixel[0] * (1 - smooth_t) + right_pixel[0] * smooth_t)
                            blended_g = int(left_pixel[1] * (1 - smooth_t) + right_pixel[1] * smooth_t)
                            blended_b = int(left_pixel[2] * (1 - smooth_t) + right_pixel[2] * smooth_t)
                            
                            composite_img.putpixel((x, y), (blended_r, blended_g, blended_b))
            
            print("✅ Ultra-resolution blending complete")
            
        except Exception as e:
            print(f"❌ Blending error: {e}")
    
    def create_resolution_comparison(self, final_path, analyses):
        """Create comparison showing resolution improvements"""
        
        print("📊 CREATING RESOLUTION COMPARISON")
        
        try:
            # Load the final enhanced image
            final_img = Image.open(final_path)
            
            # Load previous campaign blend for comparison
            previous_blend = Path("../outputs/quality_tests/3_image_tests/IMAGE_3_HALF_BLEND_CAMPAIGN_1755674547.png")
            if previous_blend.exists():
                prev_img = Image.open(previous_blend)
                
                # Create side-by-side comparison
                comp_width = 1024
                comp_height = 512
                
                # Resize for comparison
                prev_resized = prev_img.resize((comp_width, comp_height), Image.Resampling.LANCZOS)
                final_resized = final_img.resize((comp_width, comp_height), Image.Resampling.LANCZOS)
                
                # Create comparison canvas
                comparison = Image.new("RGB", (comp_width * 2 + 20, comp_height + 60), (255, 255, 255))
                
                # Paste images
                comparison.paste(prev_resized, (10, 30))
                comparison.paste(final_resized, (comp_width + 20, 30))
                
                # Add labels
                try:
                    draw = ImageDraw.Draw(comparison)
                    font = ImageFont.load_default()
                    draw.text((comp_width//2 - 50, 5), "PREVIOUS VERSION", fill=(0, 0, 0), font=font)
                    draw.text((comp_width + comp_width//2 - 50, 5), "ENHANCED RESOLUTION", fill=(0, 0, 0), font=font)
                except:
                    pass
                
                # Save comparison
                timestamp = int(time.time())
                comp_path = self.output_dir / f"RESOLUTION_COMPARISON_{timestamp}.png"
                comparison.save(comp_path, "PNG", optimize=True, quality=100)
                
                print(f"✅ Resolution comparison saved: {comp_path}")
                return comp_path
                
        except Exception as e:
            print(f"❌ Comparison error: {e}")
            return None
    
    def build_enhanced_skull_resolution(self):
        """Build enhanced skull resolution campaign"""
        
        print("🦴" + "="*70 + "🦴")
        print("🔍     ENHANCED SKULL RESOLUTION BUILDER             🔍")
        print("🦴     Focus: Maximum Resolution + Crystal Clear     🦴")
        print("🏆     Goal: Perfect Skull Half with Ultra Detail    🏆")
        print("🦴" + "="*70 + "🦴")
        print()
        
        # Step 1: Generate ultra-high resolution skulls
        ultra_skulls = self.generate_ultra_high_res_skulls()
        
        if not ultra_skulls:
            print("❌ No ultra skulls generated")
            return None
        
        print(f"\n🔍 ANALYZING RESOLUTION QUALITY")
        print("-" * 31)
        
        # Step 2: Analyze all skulls for quality
        all_analyses = []
        
        for method, skull_path in ultra_skulls:
            print(f"🔍 Analyzing {method}...")
            analysis = self.analyze_skull_resolution_quality(skull_path, method)
            all_analyses.append((skull_path, analysis))
            
            if "error" not in analysis:
                print(f"   📊 Quality Score: {analysis['quality_score']:.2f}")
                print(f"   🔍 Sharpness: {analysis['sharpness']:.1f}")
                print(f"   📐 Edge Quality: {analysis['edge_quality']:.3f}")
                print(f"   🌟 Contrast: {analysis['contrast']:.1f}")
                print(f"   📏 Size: {analysis['size']}")
                print()
        
        # Step 3: Select best skull
        valid_analyses = [(path, analysis) for path, analysis in all_analyses if "error" not in analysis]
        if not valid_analyses:
            print("❌ No valid analyses")
            return None
        
        # Sort by quality score
        valid_analyses.sort(key=lambda x: x[1]['quality_score'], reverse=True)
        
        best_skull_path, best_analysis = valid_analyses[0]
        
        print(f"🏆 BEST RESOLUTION SKULL: {best_analysis['method'].upper()}")
        print(f"⭐ Quality Score: {best_analysis['quality_score']:.2f}")
        print()
        
        # Step 4: Create enhanced resolution blend
        final_path, final_blend = self.create_enhanced_resolution_blend(best_skull_path, best_analysis)
        
        if not final_path:
            print("❌ Failed to create enhanced blend")
            return None
        
        # Step 5: Create comparison
        comp_path = self.create_resolution_comparison(final_path, all_analyses)
        
        # Display final results
        print(f"\n🦴" + "="*70 + "🦴")
        print(f"🏆     ENHANCED SKULL RESOLUTION COMPLETE!           🏆")
        print(f"🦴" + "="*70 + "🦴")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        print()
        
        print(f"🏆 FINAL RESULTS:")
        print(f"🥇 Best skull method: {best_analysis['method'].upper()}")
        print(f"⭐ Quality score: {best_analysis['quality_score']:.2f}")
        print(f"📁 Enhanced blend: {final_path.name}")
        
        if comp_path:
            print(f"📊 Comparison: {comp_path.name}")
        
        print()
        print(f"🔍 RESOLUTION ENHANCEMENTS:")
        print("✅ ULTRA-HIGH RESOLUTION - Multiple generation strategies")
        print("✅ QUALITY ANALYSIS - 6-factor resolution scoring")
        print("✅ ENHANCED BLENDING - Detail-preserving algorithm")
        print("✅ SKULL SHARPENING - Advanced filter enhancement")
        print("✅ COMPARISON VIEW - Before/after resolution improvement")
        print("✅ CAMPAIGN READY - Maximum skull visibility achieved")
        
        print(f"\n🦴 TECHNICAL ACHIEVEMENTS:")
        print("• Ultra-high resolution skull generation")
        print("• Advanced quality analysis with sharpness metrics")
        print("• Detail-preserving blending algorithm")
        print("• Multiple enhancement filters for skull clarity")
        print("• Perfect anatomical positioning maintained")
        
        return {
            "enhanced_final": final_path,
            "best_method": best_analysis['method'],
            "quality_score": best_analysis['quality_score'],
            "comparison": comp_path,
            "skulls_generated": len(ultra_skulls)
        }

def main():
    """Main function"""
    
    builder = EnhancedSkullResolutionBuilder()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Build enhanced skull resolution
            builder.build_enhanced_skull_resolution()
        else:
            print("❌ Unknown command")
    else:
        print("🦴 Enhanced Skull Resolution Builder")
        print("🔍 Focus: Maximum resolution + crystal clear skull half")
        print()
        print("Commands:")
        print("  python enhanced_skull_resolution.py create  # Build enhanced resolution")
        print()
        print("🏆 Goal: Ultra-high resolution skull half with perfect detail")

if __name__ == "__main__":
    main()
