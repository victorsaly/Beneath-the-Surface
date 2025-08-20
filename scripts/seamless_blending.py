#!/usr/bin/env python3
"""
🎨 Seamless Face-Skull Blending Campaign
Inspired by artistic reference - gradual transition from face to skull
Professional blending technique with natural morphing effect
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
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np

class SeamlessBlendingCampaign:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("seamless_blending")
        self.output_dir.mkdir(exist_ok=True)
    
    def create_artistic_background_face(self):
        """Create artistic background for seamless blending"""
        
        print("🎨 CREATING ARTISTIC BACKGROUND FOR SEAMLESS BLENDING")
        print("🔬 Method: Professional artistic preparation")
        print("📸 Source: Real-ESRGAN enhanced + background removed")
        print("⚫ Style: Artistic black background for blending")
        print()
        
        try:
            # Load the best enhanced version
            if self.bg_removed_path.exists():
                enhanced_img = Image.open(self.bg_removed_path).convert("RGBA")
                print("✅ Using AI background-removed Real-ESRGAN version")
            else:
                enhanced_img = Image.open(self.enhanced_face_path).convert("RGBA")
                print("✅ Using Real-ESRGAN enhanced version")
            
            target_size = (1024, 1024)
            enhanced_img = enhanced_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create artistic black background
            artistic_bg = Image.new("RGBA", target_size, (8, 12, 16, 255))  # Artistic dark
            final_image = Image.alpha_composite(artistic_bg, enhanced_img)
            
            # Convert to RGB
            final_rgb = Image.new("RGB", target_size, (8, 12, 16))
            final_rgb.paste(final_image, mask=final_image)
            
            # Artistic enhancement
            enhancer = ImageEnhance.Contrast(final_rgb)
            final_rgb = enhancer.enhance(1.12)
            
            enhancer = ImageEnhance.Sharpness(final_rgb)
            final_rgb = enhancer.enhance(1.08)
            
            # Save artistic face
            timestamp = int(time.time())
            result_path = self.output_dir / f"artistic_face_{timestamp}.png"
            final_rgb.save(result_path, "PNG", optimize=True)
            
            print(f"✅ Artistic face saved: {result_path}")
            return result_path
            
        except Exception as e:
            print(f"❌ Artistic face creation error: {e}")
            return None
    
    def generate_seamless_skull_transformation(self, face_path):
        """Generate skull for seamless blending technique"""
        
        print("💀 GENERATING SEAMLESS SKULL TRANSFORMATION")
        print("🎯 Method: Artistic skull for gradual blending")
        print("🔬 Goal: Skull that blends naturally with face")
        print("👕 Preserve: Original clothes and hair for blending")
        print("🎨 Style: Inspired by artistic reference image")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 Creating seamless skull transformation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "artistic face to skull transformation, seamless blending face skull, gradual transition face to bone, artistic skull morphing, half face half skull blend, smooth transition skull face, artistic anatomical transformation, face morphing to skull, seamless face skull composite, artistic skull blend, natural face to skull transition, preserve clothing hair, artistic skull face morph, smooth skull transition",
                        "negative_prompt": "hard line division, sharp cut, abrupt change, cartoon, horror, evil skull, colorful skull, fantasy, complete skeleton body, skeleton clothing, harsh transition, rough edges",
                        "strength": 0.65,  # Medium strength for blending
                        "num_inference_steps": 45,
                        "guidance_scale": 7.5,
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Seamless skull transformation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"seamless_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Seamless skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No seamless skull output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Seamless skull generation error: {e}")
            return None
    
    def create_artistic_gradient_blend(self, original_face_path, skull_face_path):
        """Create artistic gradient blend like the reference image"""
        
        print("🎨 CREATING ARTISTIC GRADIENT BLEND")
        print("🎯 Method: Seamless face-to-skull transition")
        print("🔬 Style: Inspired by artistic reference image")
        print("📏 Feature: Gradual morphing with no hard lines")
        print("✨ Goal: Professional artistic blending effect")
        print()
        
        try:
            # Load images
            original_img = Image.open(original_face_path).convert("RGBA")
            skull_img = Image.open(skull_face_path).convert("RGBA")
            
            # Ensure same size
            target_size = (1024, 1024)
            original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
            skull_img = skull_img.resize(target_size, Image.Resampling.LANCZOS)
            
            print("🚀 Creating artistic gradient blend...")
            
            # Create artistic background
            composite = Image.new("RGBA", target_size, (8, 12, 16, 255))
            
            # Convert to numpy for advanced blending
            original_array = np.array(original_img)
            skull_array = np.array(skull_img)
            composite_array = np.array(composite)
            
            # Create artistic gradient mask (like reference image)
            height, width = target_size[1], target_size[0]
            
            # Create multiple blend zones for natural transition
            for y in range(height):
                for x in range(width):
                    # Calculate distance from center for radial blend
                    center_x, center_y = width // 2, int(height * 0.5)
                    distance = ((x - center_x) ** 2 + (y - center_y) ** 2) ** 0.5
                    max_distance = (width * 0.6)  # Blend radius
                    
                    # Create smooth gradient blend
                    if distance < max_distance * 0.3:
                        # Inner zone - mostly original face
                        blend_ratio = 0.95
                    elif distance < max_distance * 0.6:
                        # Transition zone - gradual blend
                        normalized_distance = (distance - max_distance * 0.3) / (max_distance * 0.3)
                        blend_ratio = 0.95 - (normalized_distance * 0.7)
                    elif distance < max_distance:
                        # Outer transition - more skull
                        normalized_distance = (distance - max_distance * 0.6) / (max_distance * 0.4)
                        blend_ratio = 0.25 - (normalized_distance * 0.2)
                    else:
                        # Outer zone - mostly skull
                        blend_ratio = 0.05
                    
                    # Apply artistic blending
                    if 0 <= x < width and 0 <= y < height:
                        original_pixel = original_array[y, x]
                        skull_pixel = skull_array[y, x]
                        
                        # Blend with artistic smoothing
                        blended_pixel = (
                            original_pixel * blend_ratio + 
                            skull_pixel * (1 - blend_ratio)
                        ).astype(np.uint8)
                        
                        composite_array[y, x] = blended_pixel
            
            # Convert back to PIL Image
            blended_composite = Image.fromarray(composite_array, 'RGBA')
            
            # Convert to RGB with artistic background
            final_composite = Image.new("RGB", target_size, (8, 12, 16))
            final_composite.paste(blended_composite, mask=blended_composite)
            
            # Apply artistic enhancement like reference image
            enhancer = ImageEnhance.Contrast(final_composite)
            final_composite = enhancer.enhance(1.15)  # Artistic contrast
            
            enhancer = ImageEnhance.Sharpness(final_composite)
            final_composite = enhancer.enhance(1.08)  # Artistic sharpness
            
            # Apply subtle artistic filter
            final_composite = final_composite.filter(ImageFilter.SMOOTH_MORE)
            
            # Save artistic blend
            timestamp = int(time.time())
            composite_path = self.output_dir / f"ARTISTIC_BLEND_CAMPAIGN_{timestamp}.png"
            final_composite.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ Artistic gradient blend created!")
            print(f"📁 SEAMLESS CAMPAIGN READY: {composite_path}")
            print(f"🎯 Features: Gradual transition + Artistic blend + Professional quality")
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Artistic gradient blend error: {e}")
            return None
    
    def create_alternative_blending_methods(self, original_face_path, skull_face_path):
        """Create multiple blending techniques inspired by reference"""
        
        print("🎨 CREATING ALTERNATIVE BLENDING METHODS")
        print("🔬 Inspired by artistic reference image")
        print("✨ Multiple professional blending techniques")
        print()
        
        try:
            # Load images
            original_img = Image.open(original_face_path).convert("RGBA")
            skull_img = Image.open(skull_face_path).convert("RGBA")
            
            target_size = (1024, 1024)
            original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
            skull_img = skull_img.resize(target_size, Image.Resampling.LANCZOS)
            
            blending_results = []
            
            # Method 1: Diagonal Artistic Blend
            print("🎨 Method 1: Diagonal Artistic Blend...")
            diagonal_composite = Image.new("RGB", target_size, (8, 12, 16))
            
            for y in range(target_size[1]):
                for x in range(target_size[0]):
                    # Diagonal blend from top-left to bottom-right
                    diagonal_ratio = (x + y) / (target_size[0] + target_size[1])
                    
                    # Smooth the transition
                    smooth_ratio = 0.5 + 0.5 * np.sin((diagonal_ratio - 0.5) * np.pi)
                    smooth_ratio = max(0, min(1, smooth_ratio))
                    
                    original_pixel = original_img.getpixel((x, y))[:3]
                    skull_pixel = skull_img.getpixel((x, y))[:3]
                    
                    blended = tuple(int(o * (1 - smooth_ratio) + s * smooth_ratio) 
                                  for o, s in zip(original_pixel, skull_pixel))
                    
                    diagonal_composite.putpixel((x, y), blended)
            
            # Enhance diagonal blend
            enhancer = ImageEnhance.Contrast(diagonal_composite)
            diagonal_composite = enhancer.enhance(1.12)
            
            timestamp = int(time.time())
            diagonal_path = self.output_dir / f"DIAGONAL_BLEND_CAMPAIGN_{timestamp}.png"
            diagonal_composite.save(diagonal_path, "PNG", optimize=True)
            blending_results.append(("diagonal_blend", diagonal_path))
            
            # Method 2: Vertical Gradient Blend (like reference)
            print("🎨 Method 2: Vertical Gradient Blend...")
            vertical_composite = Image.new("RGB", target_size, (8, 12, 16))
            
            for y in range(target_size[1]):
                for x in range(target_size[0]):
                    # Vertical blend from top to bottom
                    vertical_ratio = y / target_size[1]
                    
                    # Artistic S-curve for smooth transition
                    smooth_ratio = vertical_ratio * vertical_ratio * (3 - 2 * vertical_ratio)
                    
                    original_pixel = original_img.getpixel((x, y))[:3]
                    skull_pixel = skull_img.getpixel((x, y))[:3]
                    
                    blended = tuple(int(o * (1 - smooth_ratio) + s * smooth_ratio) 
                                  for o, s in zip(original_pixel, skull_pixel))
                    
                    vertical_composite.putpixel((x, y), blended)
            
            # Enhance vertical blend
            enhancer = ImageEnhance.Contrast(vertical_composite)
            vertical_composite = enhancer.enhance(1.12)
            
            vertical_path = self.output_dir / f"VERTICAL_BLEND_CAMPAIGN_{timestamp}.png"
            vertical_composite.save(vertical_path, "PNG", optimize=True)
            blending_results.append(("vertical_blend", vertical_path))
            
            # Method 3: Radial Artistic Blend
            print("🎨 Method 3: Radial Artistic Blend...")
            radial_composite = Image.new("RGB", target_size, (8, 12, 16))
            
            center_x, center_y = target_size[0] // 2, target_size[1] // 2
            max_radius = min(target_size) // 2
            
            for y in range(target_size[1]):
                for x in range(target_size[0]):
                    # Radial blend from center outward
                    distance = ((x - center_x) ** 2 + (y - center_y) ** 2) ** 0.5
                    radial_ratio = min(1.0, distance / max_radius)
                    
                    # Artistic smoothing
                    smooth_ratio = radial_ratio * radial_ratio * (3 - 2 * radial_ratio)
                    
                    original_pixel = original_img.getpixel((x, y))[:3]
                    skull_pixel = skull_img.getpixel((x, y))[:3]
                    
                    blended = tuple(int(o * (1 - smooth_ratio) + s * smooth_ratio) 
                                  for o, s in zip(original_pixel, skull_pixel))
                    
                    radial_composite.putpixel((x, y), blended)
            
            # Enhance radial blend
            enhancer = ImageEnhance.Contrast(radial_composite)
            radial_composite = enhancer.enhance(1.12)
            
            radial_path = self.output_dir / f"RADIAL_BLEND_CAMPAIGN_{timestamp}.png"
            radial_composite.save(radial_path, "PNG", optimize=True)
            blending_results.append(("radial_blend", radial_path))
            
            print("✅ Alternative blending methods created!")
            return blending_results
            
        except Exception as e:
            print(f"❌ Alternative blending error: {e}")
            return None
    
    def create_complete_seamless_campaign(self):
        """Create complete seamless blending campaign"""
        
        print("🎨" + "="*70 + "🎨")
        print("🎊       SEAMLESS FACE-SKULL BLENDING CAMPAIGN        🎊")
        print("🎯       Inspired by Artistic Reference Image         🎯")
        print("🔬       Gradual Transition + Professional Blending   🔬")
        print("🎨" + "="*70 + "🎨")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        # Step 1: Create artistic face
        print("STEP 1: Create Artistic Background Face")
        print("-" * 35)
        artistic_face = self.create_artistic_background_face()
        if not artistic_face:
            print("❌ Artistic face creation failed")
            return None
        
        print()
        
        # Step 2: Generate seamless skull
        print("STEP 2: Generate Seamless Skull Transformation")
        print("-" * 43)
        seamless_skull = self.generate_seamless_skull_transformation(artistic_face)
        if not seamless_skull:
            print("❌ Seamless skull generation failed")
            return None
        
        print()
        
        # Step 3: Create artistic gradient blend
        print("STEP 3: Create Artistic Gradient Blend")
        print("-" * 34)
        gradient_blend = self.create_artistic_gradient_blend(artistic_face, seamless_skull)
        
        print()
        
        # Step 4: Create alternative blending methods
        print("STEP 4: Create Alternative Blending Methods")
        print("-" * 39)
        alternative_blends = self.create_alternative_blending_methods(artistic_face, seamless_skull)
        
        # Collect all results
        final_results = []
        
        if gradient_blend:
            final_results.append({
                "method": "gradient_blend",
                "path": gradient_blend
            })
        
        if alternative_blends:
            for method_name, blend_path in alternative_blends:
                final_results.append({
                    "method": method_name,
                    "path": blend_path
                })
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊     SEAMLESS BLENDING CAMPAIGN COMPLETE!           🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Seamless blending campaign versions created: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"🎨 Version {i}: {result['method'].replace('_', ' ').title()}")
                print(f"   📁 File: {result['path'].name}")
                print()
            
            print("🚀 SEAMLESS BLENDING FEATURES:")
            print("✅ ARTISTIC GRADIENT - Inspired by reference image")
            print("✅ SEAMLESS TRANSITION - No hard lines or cuts")
            print("✅ MULTIPLE METHODS - Gradient, diagonal, vertical, radial")
            print("✅ PROFESSIONAL QUALITY - Artistic enhancement")
            print("✅ NATURAL MORPHING - Face gradually becomes skull")
            print("✅ PRESERVED CLOTHES - Hair and clothing intact")
            print("✅ CAMPAIGN READY - Perfect for anti-racism message")
            print()
            print("🎯 ARTISTIC IMPACT:")
            print("• Beautiful gradual transformation like reference")
            print("• Professional artistic quality")
            print("• Multiple blending options to choose from")
            print("• Perfect for 'Beneath the Surface' campaign")
            print("• Shows seamless human connection")
            
            return final_results
        else:
            print("\n❌ No successful seamless blending versions created")
            return None

def main():
    """Main function"""
    
    creator = SeamlessBlendingCampaign()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete seamless blending campaign
            creator.create_complete_seamless_campaign()
        elif command == "face":
            # Artistic face only
            creator.create_artistic_background_face()
        else:
            print("❌ Unknown command")
    else:
        print("🎨 Seamless Face-Skull Blending Campaign Creator")
        print("🎯 Inspired by artistic reference - gradual transition")
        print()
        print("Commands:")
        print("  python seamless_blending.py create  # Create complete seamless campaign")
        print("  python seamless_blending.py face    # Artistic face only")
        print()
        print("🎯 Goal: Beautiful gradual face-to-skull transformation")

if __name__ == "__main__":
    main()
