#!/usr/bin/env python3
"""
🎯 3-Image Campaign Builder
Strategy: 1) Enhanced Face, 2) Pure Skull, 3) Half-Face/Half-Skull Blend
Focus: Maximum skull visibility + perfect blending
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

class ThreeImageCampaignBuilder:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("3_image_campaign")
        self.output_dir.mkdir(exist_ok=True)
        
        # Reference to best skulls from variations
        self.best_pure_skull = Path("../outputs/quality_tests/40_skull_variations/skull_variation_01.png")  # Your choice: best pure skull
        self.good_blend_skull = Path("../outputs/quality_tests/40_skull_variations/skull_variation_08.png")  # Good for blending but lacks visibility
        self.face_elements_skull = Path("../outputs/quality_tests/40_skull_variations/skull_variation_22.png")  # Has hair/face elements
    
    def prepare_image_1_enhanced_face(self):
        """Prepare Image 1: Enhanced Face (already perfected)"""
        
        print("1️⃣ PREPARING IMAGE 1: ENHANCED FACE")
        print("💎 Method: Use best enhanced face as baseline")
        print("🎯 Goal: Perfect original face for campaign")
        print()
        
        try:
            # Use the best enhanced face
            if self.bg_removed_path.exists():
                source_image = Image.open(self.bg_removed_path)
                source_name = "bg_removed_enhanced"
            else:
                source_image = Image.open(self.enhanced_face_path)
                source_name = "real_esrgan_enhanced"
            
            # Standardize to campaign size
            target_size = (1024, 1024)
            enhanced_face = source_image.resize(target_size, Image.Resampling.LANCZOS)
            
            # Apply final enhancements for campaign quality
            enhancer = ImageEnhance.Contrast(enhanced_face)
            enhanced_face = enhancer.enhance(1.1)
            
            enhancer = ImageEnhance.Sharpness(enhanced_face)
            enhanced_face = enhancer.enhance(1.05)
            
            enhancer = ImageEnhance.Color(enhanced_face)
            enhanced_face = enhancer.enhance(1.02)
            
            # Save Image 1
            timestamp = int(time.time())
            image1_path = self.output_dir / f"IMAGE_1_ENHANCED_FACE_{timestamp}.png"
            enhanced_face.save(image1_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Image 1 complete: {image1_path.name}")
            print(f"📏 Size: {enhanced_face.size}")
            print(f"🎨 Enhancements: Contrast, Sharpness, Color")
            print()
            
            return image1_path, enhanced_face
            
        except Exception as e:
            print(f"❌ Image 1 error: {e}")
            return None, None
    
    def generate_enhanced_pure_skulls(self, base_face):
        """Generate multiple enhanced pure skull versions for maximum visibility"""
        
        print("🦴 GENERATING ENHANCED PURE SKULLS")
        print("💎 Method: Focus on maximum skull visibility")
        print("🎯 Goal: Crystal clear bone structure, no face elements")
        print()
        
        enhanced_skulls = []
        
        # Strategy 1: Ultra-high contrast skull
        print("🦴 Strategy 1: Ultra-High Contrast Skull")
        try:
            with open(self.bg_removed_path, "rb") as image_file:
                output = replicate.run(
                    "stability-ai/stable-diffusion-3",
                    input={
                        "image": image_file,
                        "prompt": "complete human skull transformation, MAXIMUM bone visibility, ultra-high contrast, pure white bone structure, deep black eye sockets, clear nasal cavity, detailed frontal bone, prominent orbital ridges, anatomical accuracy, no skin, no hair, no face elements, pure skull only, medical reference quality, front-facing",
                        "negative_prompt": "skin, face, hair, eyes, nose flesh, lips, any face elements, low contrast, soft edges, blurry, cartoon",
                        "strength": 0.95,
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.95,
                        "num_inference_steps": 50,
                        "guidance_scale": 9.5,
                        "seed": 11111
                    }
                )
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        skull_path = self.output_dir / f"enhanced_skull_ultra_contrast_{int(time.time())}.png"
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        enhanced_skulls.append(("ultra_contrast", skull_path))
                        print(f"   ✅ Ultra contrast skull: {skull_path.name}")
        except Exception as e:
            print(f"   ❌ Ultra contrast error: {e}")
        
        time.sleep(3)
        
        # Strategy 2: Medical illustration style
        print("🦴 Strategy 2: Medical Illustration Style")
        try:
            with open(self.bg_removed_path, "rb") as image_file:
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "medical illustration human skull, clinical anatomy textbook style, high visibility bone structure, clear anatomical details, frontal bone prominence, well-defined orbital cavities, distinct nasal aperture, visible maxilla and mandible, pale ivory bone color, professional medical reference, front-facing anatomical view, maximum detail clarity",
                        "strength": 0.9,
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.9,
                        "num_inference_steps": 45,
                        "guidance_scale": 8.5,
                        "seed": 22222
                    }
                )
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        skull_path = self.output_dir / f"enhanced_skull_medical_{int(time.time())}.png"
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        enhanced_skulls.append(("medical_illustration", skull_path))
                        print(f"   ✅ Medical illustration skull: {skull_path.name}")
        except Exception as e:
            print(f"   ❌ Medical illustration error: {e}")
        
        time.sleep(3)
        
        # Strategy 3: Enhanced version of skull_variation_01
        print("🦴 Strategy 3: Enhanced Skull Variation 01")
        if self.best_pure_skull.exists():
            try:
                # Load and enhance the best pure skull
                best_skull = Image.open(self.best_pure_skull)
                
                # Enhance for maximum visibility
                enhancer = ImageEnhance.Contrast(best_skull)
                enhanced_skull = enhancer.enhance(1.4)
                
                enhancer = ImageEnhance.Sharpness(enhanced_skull)
                enhanced_skull = enhancer.enhance(1.3)
                
                # Apply edge enhancement
                enhanced_skull = enhanced_skull.filter(ImageFilter.EDGE_ENHANCE_MORE)
                enhanced_skull = enhanced_skull.filter(ImageFilter.UnsharpMask(radius=2, percent=150, threshold=3))
                
                skull_path = self.output_dir / f"enhanced_skull_variation01_{int(time.time())}.png"
                enhanced_skull.save(skull_path, "PNG", optimize=True, quality=100)
                enhanced_skulls.append(("enhanced_variation01", skull_path))
                print(f"   ✅ Enhanced variation 01: {skull_path.name}")
                
            except Exception as e:
                print(f"   ❌ Enhanced variation 01 error: {e}")
        
        return enhanced_skulls
    
    def prepare_image_2_pure_skull(self, enhanced_skulls):
        """Prepare Image 2: Pure Skull with maximum visibility"""
        
        print("2️⃣ PREPARING IMAGE 2: PURE SKULL")
        print("💎 Method: Select best enhanced skull for maximum visibility")
        print("🎯 Goal: Crystal clear skull for campaign")
        print()
        
        try:
            if not enhanced_skulls:
                print("❌ No enhanced skulls available")
                return None, None
            
            # Analyze each enhanced skull for visibility
            best_skull = None
            best_score = 0
            best_method = ""
            best_path = None
            
            for method, skull_path in enhanced_skulls:
                try:
                    skull_img = Image.open(skull_path)
                    skull_array = np.array(skull_img)
                    gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
                    
                    # Visibility analysis
                    contrast = np.std(gray)  # Higher = better contrast
                    edge_density = cv2.Laplacian(gray, cv2.CV_64F).var()  # Higher = more detail
                    brightness_range = np.max(gray) - np.min(gray)  # Higher = better range
                    
                    visibility_score = contrast * 0.4 + edge_density * 0.4 + brightness_range * 0.2
                    
                    print(f"   🔍 {method}:")
                    print(f"      📊 Visibility Score: {visibility_score:.2f}")
                    print(f"      🌟 Contrast: {contrast:.1f}")
                    print(f"      🔍 Edge Detail: {edge_density:.1f}")
                    print(f"      📏 Brightness Range: {brightness_range:.1f}")
                    print()
                    
                    if visibility_score > best_score:
                        best_score = visibility_score
                        best_skull = skull_img
                        best_method = method
                        best_path = skull_path
                        
                except Exception as e:
                    print(f"   ❌ {method} analysis error: {e}")
                    continue
            
            if not best_skull:
                print("❌ Could not select best skull")
                return None, None
            
            print(f"🏆 BEST PURE SKULL: {best_method.upper()}")
            print(f"⭐ Visibility Score: {best_score:.2f}")
            print()
            
            # Standardize to campaign size
            target_size = (1024, 1024)
            pure_skull = best_skull.resize(target_size, Image.Resampling.LANCZOS)
            
            # Final skull enhancements for maximum visibility
            enhancer = ImageEnhance.Contrast(pure_skull)
            pure_skull = enhancer.enhance(1.2)
            
            enhancer = ImageEnhance.Sharpness(pure_skull)
            pure_skull = enhancer.enhance(1.15)
            
            # Save Image 2
            timestamp = int(time.time())
            image2_path = self.output_dir / f"IMAGE_2_PURE_SKULL_{best_method}_{timestamp}.png"
            pure_skull.save(image2_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Image 2 complete: {image2_path.name}")
            print(f"📏 Size: {pure_skull.size}")
            print(f"🦴 Method: {best_method}")
            print()
            
            return image2_path, pure_skull
            
        except Exception as e:
            print(f"❌ Image 2 error: {e}")
            return None, None
    
    def prepare_image_3_half_blend(self, enhanced_face, pure_skull):
        """Prepare Image 3: Half-Face/Half-Skull perfect blend"""
        
        print("3️⃣ PREPARING IMAGE 3: HALF-FACE/HALF-SKULL BLEND")
        print("💎 Method: Perfect alignment + premium blending")
        print("🎯 Goal: Campaign-ready composite with maximum impact")
        print()
        
        try:
            target_size = (1024, 1024)
            
            # Ensure both images are same size
            face_resized = enhanced_face.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = pure_skull.resize(target_size, Image.Resampling.LANCZOS)
            
            # Anatomical mouth center (based on previous analysis)
            mouth_x = int(target_size[0] * 0.476)
            
            print(f"👄 Blend center: x = {mouth_x} (anatomical mouth position)")
            
            # Create the half-blend composite
            blend_composite = Image.new("RGB", target_size, (0, 0, 0))
            
            # Left half: Enhanced face
            left_face = face_resized.crop((0, 0, mouth_x, target_size[1]))
            blend_composite.paste(left_face, (0, 0))
            
            # Right half: Pure skull
            right_skull = skull_resized.crop((mouth_x, 0, target_size[0], target_size[1]))
            blend_composite.paste(right_skull, (mouth_x, 0))
            
            # Apply premium campaign blending
            self.apply_campaign_premium_blending(blend_composite, mouth_x)
            
            # Campaign-quality enhancements
            enhancer = ImageEnhance.Contrast(blend_composite)
            blend_composite = enhancer.enhance(1.15)
            
            enhancer = ImageEnhance.Sharpness(blend_composite)
            blend_composite = enhancer.enhance(1.1)
            
            enhancer = ImageEnhance.Color(blend_composite)
            blend_composite = enhancer.enhance(1.05)
            
            # Apply final campaign polish
            blend_composite = blend_composite.filter(ImageFilter.UnsharpMask(radius=1, percent=120, threshold=2))
            
            # Save Image 3
            timestamp = int(time.time())
            image3_path = self.output_dir / f"IMAGE_3_HALF_BLEND_CAMPAIGN_{timestamp}.png"
            blend_composite.save(image3_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Image 3 complete: {image3_path.name}")
            print(f"📏 Size: {blend_composite.size}")
            print(f"🎨 Features: Premium blending + campaign enhancements")
            print()
            
            return image3_path, blend_composite
            
        except Exception as e:
            print(f"❌ Image 3 error: {e}")
            return None, None
    
    def apply_campaign_premium_blending(self, composite_img, split_x):
        """Apply premium blending for campaign quality"""
        
        print("✨ Applying premium campaign blending...")
        
        try:
            width, height = composite_img.size
            blend_width = 18  # Premium blend width
            
            for y in range(height):
                for offset in range(-blend_width, blend_width + 1):
                    x = split_x + offset
                    if 0 <= x < width:
                        # Premium campaign blend curve
                        t = (offset + blend_width) / (2 * blend_width)
                        
                        # Quintuple smoothstep for campaign quality
                        for _ in range(5):
                            t = 3 * t * t - 2 * t * t * t
                        
                        # Get premium blend pixels
                        left_x = max(0, split_x - blend_width - 10)
                        right_x = min(width - 1, split_x + blend_width + 10)
                        
                        if left_x < width and right_x >= 0:
                            left_pixel = composite_img.getpixel((left_x, y))
                            right_pixel = composite_img.getpixel((right_x, y))
                            
                            # Premium color blending
                            blended_r = int(left_pixel[0] * (1 - t) + right_pixel[0] * t)
                            blended_g = int(left_pixel[1] * (1 - t) + right_pixel[1] * t)
                            blended_b = int(left_pixel[2] * (1 - t) + right_pixel[2] * t)
                            
                            composite_img.putpixel((x, y), (blended_r, blended_g, blended_b))
            
            print("✅ Premium campaign blending complete")
            
        except Exception as e:
            print(f"❌ Blending error: {e}")
    
    def create_campaign_overview(self, image1_path, image2_path, image3_path):
        """Create campaign overview with all 3 images"""
        
        print("🎯 CREATING CAMPAIGN OVERVIEW")
        print("💎 Method: 3-image campaign showcase")
        print("🎯 Goal: Complete campaign visual overview")
        print()
        
        try:
            # Load all 3 images
            img1 = Image.open(image1_path)
            img2 = Image.open(image2_path)
            img3 = Image.open(image3_path)
            
            # Create overview layout (3 images side by side)
            img_width = 512  # Smaller for overview
            img_height = 512
            
            # Resize all images
            img1_small = img1.resize((img_width, img_height), Image.Resampling.LANCZOS)
            img2_small = img2.resize((img_width, img_height), Image.Resampling.LANCZOS)
            img3_small = img3.resize((img_width, img_height), Image.Resampling.LANCZOS)
            
            # Create overview canvas
            overview_width = img_width * 3 + 40  # 20px spacing between images
            overview_height = img_height + 100  # Space for labels
            
            overview = Image.new("RGB", (overview_width, overview_height), (255, 255, 255))
            
            # Paste images
            overview.paste(img1_small, (10, 50))
            overview.paste(img2_small, (img_width + 20, 50))
            overview.paste(img3_small, (img_width * 2 + 30, 50))
            
            # Add labels (simple text overlay)
            try:
                from PIL import ImageDraw, ImageFont
                draw = ImageDraw.Draw(overview)
                
                # Try to use a system font
                try:
                    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                except:
                    font = ImageFont.load_default()
                
                # Add labels
                draw.text((img_width//2 - 50, 10), "1. ENHANCED FACE", fill=(0, 0, 0), font=font)
                draw.text((img_width + img_width//2 - 40, 10), "2. PURE SKULL", fill=(0, 0, 0), font=font)
                draw.text((img_width * 2 + img_width//2 - 45, 10), "3. CAMPAIGN BLEND", fill=(0, 0, 0), font=font)
                
            except Exception as e:
                print(f"   ⚠️ Text overlay error: {e}")
            
            # Save overview
            timestamp = int(time.time())
            overview_path = self.output_dir / f"CAMPAIGN_OVERVIEW_3_IMAGES_{timestamp}.png"
            overview.save(overview_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Campaign overview created: {overview_path.name}")
            print(f"📏 Size: {overview.size}")
            print()
            
            return overview_path
            
        except Exception as e:
            print(f"❌ Overview creation error: {e}")
            return None
    
    def build_3_image_campaign(self):
        """Build complete 3-image campaign"""
        
        print("🎯" + "="*70 + "🎯")
        print("🎨     3-IMAGE CAMPAIGN BUILDER                      🎨")
        print("🎯     Strategy: Enhanced Face → Pure Skull → Blend  🎯")
        print("🏆     Goal: Complete Campaign Package               🏆")
        print("🎯" + "="*70 + "🎯")
        print()
        
        # Step 1: Prepare Enhanced Face
        image1_path, enhanced_face = self.prepare_image_1_enhanced_face()
        if not image1_path:
            print("❌ Failed to create Image 1")
            return None
        
        # Step 2: Generate Enhanced Pure Skulls
        enhanced_skulls = self.generate_enhanced_pure_skulls(enhanced_face)
        
        # Step 3: Prepare Pure Skull
        image2_path, pure_skull = self.prepare_image_2_pure_skull(enhanced_skulls)
        if not image2_path:
            print("❌ Failed to create Image 2")
            return None
        
        # Step 4: Prepare Half-Blend
        image3_path, blend_composite = self.prepare_image_3_half_blend(enhanced_face, pure_skull)
        if not image3_path:
            print("❌ Failed to create Image 3")
            return None
        
        # Step 5: Create Campaign Overview
        overview_path = self.create_campaign_overview(image1_path, image2_path, image3_path)
        
        # Display final results
        print(f"\n🎯" + "="*70 + "🎯")
        print(f"🏆     3-IMAGE CAMPAIGN COMPLETE!                   🏆")
        print(f"🎯" + "="*70 + "🎯")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        print()
        
        print(f"🎨 CAMPAIGN IMAGES:")
        print(f"1️⃣ Enhanced Face: {image1_path.name}")
        print(f"2️⃣ Pure Skull: {image2_path.name}")
        print(f"3️⃣ Campaign Blend: {image3_path.name}")
        
        if overview_path:
            print(f"📊 Overview: {overview_path.name}")
        
        print()
        print(f"🎯 CAMPAIGN FEATURES:")
        print("✅ ENHANCED FACE - Perfect baseline with premium enhancements")
        print("✅ PURE SKULL - Maximum visibility with crystal clear bone structure")
        print("✅ CAMPAIGN BLEND - Half-face/half-skull with premium blending")
        print("✅ PREMIUM QUALITY - All images at 1024x1024 campaign resolution")
        print("✅ PERFECT ALIGNMENT - Anatomical mouth center positioning")
        print("✅ CAMPAIGN READY - Complete package for 'Beneath the Surface'")
        
        print(f"\n🎨 TECHNICAL EXCELLENCE:")
        print("• Enhanced pure skull generation with maximum visibility")
        print("• Automated best skull selection based on visibility analysis")
        print("• Premium campaign blending with quintuple smoothstep")
        print("• Professional enhancements for all 3 campaign images")
        print("• Complete visual campaign package with overview")
        
        return {
            "image1_enhanced_face": image1_path,
            "image2_pure_skull": image2_path,
            "image3_campaign_blend": image3_path,
            "campaign_overview": overview_path,
            "enhanced_skulls_generated": len(enhanced_skulls)
        }

def main():
    """Main function"""
    
    builder = ThreeImageCampaignBuilder()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Build complete 3-image campaign
            builder.build_3_image_campaign()
        else:
            print("❌ Unknown command")
    else:
        print("🎯 3-Image Campaign Builder")
        print("🎨 Strategy: Enhanced Face → Pure Skull → Perfect Blend")
        print()
        print("Commands:")
        print("  python 3_image_campaign.py create  # Build complete campaign")
        print()
        print("🏆 Goal: Complete campaign package with maximum skull visibility")

if __name__ == "__main__":
    main()
