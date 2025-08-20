#!/usr/bin/env python3
"""
🖼️ Background Removal + Clean Campaign Version
Enhance the Real-ESRGAN face with background removal for cleaner campaign image
"""

import os
import sys
import time
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

class BackgroundRemovalEnhancer:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.output_dir = Path("background_removed_campaign")
        self.output_dir.mkdir(exist_ok=True)
    
    def remove_background_ai(self):
        """Remove background using AI background removal"""
        
        print("🖼️  AI BACKGROUND REMOVAL")
        print("🎯 Method: AI-powered background removal")
        print("🔬 Goal: Clean professional background")
        print("📸 Source: Real-ESRGAN enhanced face")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(self.enhanced_face_path, "rb") as image_file:
                print("🚀 Removing background...")
                start_time = time.time()
                
                # Use AI background removal model
                output = replicate.run(
                    "cjwbw/rembg:fb8af171cfa1616ddcf1242c093f9c46bcada5ad4cf6f2fbe8b81b330ec5c003",
                    input={
                        "image": image_file
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    print(f"✅ Background removal complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(output)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        result_path = self.output_dir / f"bg_removed_real_esrgan_{timestamp}.png"
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Background removed: {result_path}")
                        return result_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Background removal error: {e}")
            return None
    
    def create_clean_background_version(self, bg_removed_path):
        """Create clean professional background version"""
        
        print("🎨 CREATING CLEAN BACKGROUND VERSION")
        print("🎯 Method: Professional background replacement")
        print("🔬 Goal: Campaign-ready clean image")
        print()
        
        try:
            # Load transparent background image
            transparent_img = Image.open(bg_removed_path).convert("RGBA")
            
            # Create different background options
            backgrounds = {
                "white_professional": (255, 255, 255, 255),
                "light_grey": (248, 248, 248, 255),
                "campaign_blue": (240, 245, 255, 255),
                "soft_gradient": None  # Special gradient background
            }
            
            results = []
            
            for bg_name, bg_color in backgrounds.items():
                print(f"🎨 Creating {bg_name} background...")
                
                if bg_name == "soft_gradient":
                    # Create soft gradient background
                    gradient_bg = Image.new("RGBA", transparent_img.size, (255, 255, 255, 255))
                    draw = ImageDraw.Draw(gradient_bg)
                    
                    # Create vertical gradient from light blue to white
                    height = gradient_bg.height
                    for y in range(height):
                        ratio = y / height
                        r = int(240 + (255 - 240) * ratio)
                        g = int(245 + (255 - 245) * ratio)
                        b = int(255)
                        draw.line([(0, y), (gradient_bg.width, y)], fill=(r, g, b, 255))
                    
                    final_bg = gradient_bg
                else:
                    # Create solid color background
                    final_bg = Image.new("RGBA", transparent_img.size, bg_color)
                
                # Composite transparent image on background
                final_image = Image.alpha_composite(final_bg, transparent_img)
                
                # Convert to RGB for final save
                final_rgb = Image.new("RGB", final_image.size, (255, 255, 255))
                final_rgb.paste(final_image, mask=final_image)
                
                # Save result
                timestamp = int(time.time())
                result_path = self.output_dir / f"clean_{bg_name}_real_esrgan_{timestamp}.png"
                final_rgb.save(result_path, "PNG", optimize=True)
                
                results.append({
                    "background": bg_name,
                    "path": result_path
                })
                
                print(f"✅ {bg_name} version saved: {result_path}")
            
            return results
            
        except Exception as e:
            print(f"❌ Clean background creation error: {e}")
            return None
    
    def create_skeleton_with_clean_face(self, clean_face_path):
        """Generate skeleton composite using clean background face"""
        
        print("🦴 GENERATING SKELETON WITH CLEAN BACKGROUND FACE")
        print("🎯 Method: Medical accurate skeleton")
        print("🔬 Source: Clean background Real-ESRGAN face")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(clean_face_path, "rb") as image_file:
                print("🚀 Generating clean skeleton...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "medical skull anatomy, transparent bone structure, anatomical accuracy, scientific illustration, clean white bones, medical visualization, front facing skull, detailed cranium structure, clean white background",
                        "negative_prompt": "horror, scary, gore, disturbing, dark, shadows, evil, death, creepy, halloween, zombie, ghost, messy background",
                        "strength": 0.35,
                        "num_inference_steps": 30,
                        "guidance_scale": 7.5,
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Clean skeleton generation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        clean_face_name = clean_face_path.stem
                        skeleton_path = self.output_dir / f"clean_skeleton_{clean_face_name}_{timestamp}.png"
                        
                        with open(skeleton_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Clean skeleton saved: {skeleton_path}")
                        return skeleton_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No skeleton output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Clean skeleton generation error: {e}")
            return None
    
    def create_final_clean_composite(self, clean_face_path, clean_skeleton_path):
        """Create final clean composite for campaign"""
        
        print("🎨 CREATING FINAL CLEAN COMPOSITE")
        print("🎯 Clean face + Clean skeleton = Perfect campaign image")
        print()
        
        try:
            # Load images
            face_img = Image.open(clean_face_path).convert("RGBA")
            skeleton_img = Image.open(clean_skeleton_path).convert("RGBA")
            
            # Ensure same size
            target_size = (1024, 1024)
            face_img = face_img.resize(target_size, Image.Resampling.LANCZOS)
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            print("🚀 Creating clean composite...")
            
            # Create half-and-half composite
            composite = Image.new("RGBA", target_size, (255, 255, 255, 255))
            
            # Left half: Clean face
            left_half = face_img.crop((0, 0, target_size[0] // 2, target_size[1]))
            composite.paste(left_half, (0, 0))
            
            # Right half: Clean skeleton
            right_half = skeleton_img.crop((target_size[0] // 2, 0, target_size[0], target_size[1]))
            composite.paste(right_half, (target_size[0] // 2, 0))
            
            # Add professional center line blend
            blend_width = 8
            center_x = target_size[0] // 2
            
            for x in range(max(0, center_x - blend_width), min(target_size[0], center_x + blend_width)):
                alpha = abs(x - center_x) / blend_width
                for y in range(target_size[1]):
                    if x < center_x:
                        face_pixel = face_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(f * alpha + s * (1 - alpha)) for f, s in zip(face_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
                    else:
                        face_pixel = face_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(s * alpha + f * (1 - alpha)) for f, s in zip(face_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
            
            # Convert to RGB and save
            final_composite = Image.new("RGB", target_size, (255, 255, 255))
            final_composite.paste(composite, mask=composite)
            
            timestamp = int(time.time())
            face_bg_name = clean_face_path.stem.split('_')[1]  # Extract background type
            composite_path = self.output_dir / f"FINAL_CAMPAIGN_{face_bg_name}_background_{timestamp}.png"
            final_composite.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ Final clean composite created!")
            print(f"📁 CAMPAIGN READY: {composite_path}")
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Final composite creation error: {e}")
            return None
    
    def create_complete_clean_campaign(self):
        """Create complete clean campaign workflow"""
        
        print("🎭" + "="*70 + "🎭")
        print("🎊        CLEAN BACKGROUND CAMPAIGN CREATION           🎊")
        print("🎯        Real-ESRGAN + Background Removal + Skeleton  🎯")
        print("🔬        Perfect Professional Campaign Quality        🔬")
        print("🎭" + "="*70 + "🎭")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        # Step 1: Remove background
        print("STEP 1: Remove Background")
        print("-" * 30)
        bg_removed_path = self.remove_background_ai()
        if not bg_removed_path:
            print("❌ Background removal failed")
            return None
        
        print()
        
        # Step 2: Create clean background versions
        print("STEP 2: Create Clean Background Versions")
        print("-" * 45)
        clean_versions = self.create_clean_background_version(bg_removed_path)
        if not clean_versions:
            print("❌ Clean background creation failed")
            return None
        
        print()
        
        # Step 3: Create skeleton composites for each clean version
        print("STEP 3: Create Clean Skeleton Composites")
        print("-" * 40)
        
        final_results = []
        
        for version in clean_versions:
            bg_name = version["background"]
            clean_face_path = version["path"]
            
            print(f"\n🎨 Processing {bg_name} version...")
            
            # Generate skeleton
            clean_skeleton_path = self.create_skeleton_with_clean_face(clean_face_path)
            if clean_skeleton_path:
                # Create final composite
                final_composite_path = self.create_final_clean_composite(clean_face_path, clean_skeleton_path)
                if final_composite_path:
                    final_results.append({
                        "background": bg_name,
                        "face": clean_face_path,
                        "skeleton": clean_skeleton_path,
                        "composite": final_composite_path
                    })
            
            time.sleep(3)  # Rate limiting
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊        CLEAN CAMPAIGN CREATION COMPLETE!            🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Clean campaign versions created: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"🎨 Version {i}: {result['background'].replace('_', ' ').title()}")
                print(f"   📁 Final composite: {result['composite'].name}")
                print()
            
            print("🚀 CAMPAIGN RECOMMENDATIONS:")
            print("1. 🖼️  White Professional - Clean, medical campaign style")
            print("2. 🎨 Light Grey - Soft, approachable campaign style")  
            print("3. 💙 Campaign Blue - Branded, professional campaign style")
            print("4. 🌈 Soft Gradient - Premium, artistic campaign style")
            
            return final_results
        else:
            print("\n❌ No successful clean versions created")
            return None

def main():
    """Main function"""
    
    enhancer = BackgroundRemovalEnhancer()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete clean campaign
            enhancer.create_complete_clean_campaign()
        elif command == "remove":
            # Background removal only
            enhancer.remove_background_ai()
        else:
            print("❌ Unknown command")
    else:
        print("🖼️  Background Removal + Clean Campaign Creator")
        print("🎯 Perfect for Real-ESRGAN enhanced face")
        print()
        print("Commands:")
        print("  python clean_background_campaign.py create  # Create complete clean campaign")
        print("  python clean_background_campaign.py remove  # Background removal only")
        print()
        print("🎯 Goal: Professional clean campaign images with multiple background options")

if __name__ == "__main__":
    main()
