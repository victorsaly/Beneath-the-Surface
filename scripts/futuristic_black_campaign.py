#!/usr/bin/env python3
"""
🖤 Futuristic Black Background Campaign Creator
Create high-tech campaign image: Enhanced face + Futuristic skeleton + Black background
Perfect for modern "Beneath the Surface" campaign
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

class FuturisticBlackCampaign:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("futuristic_black_campaign")
        self.output_dir.mkdir(exist_ok=True)
    
    def create_futuristic_black_background_face(self):
        """Create enhanced face with futuristic black background"""
        
        print("🖤 CREATING FUTURISTIC BLACK BACKGROUND FACE")
        print("🎯 Method: Professional black background")
        print("🔬 Style: High-tech, modern, futuristic")
        print("📸 Source: Real-ESRGAN enhanced face")
        print()
        
        try:
            # Load transparent background image
            if self.bg_removed_path.exists():
                transparent_img = Image.open(self.bg_removed_path).convert("RGBA")
                print("✅ Using AI background-removed version")
            else:
                print("⚠️  Using original enhanced face")
                transparent_img = Image.open(self.enhanced_face_path).convert("RGBA")
            
            print("🚀 Creating futuristic black background...")
            
            # Create futuristic black background variations
            target_size = (1024, 1024)
            transparent_img = transparent_img.resize(target_size, Image.Resampling.LANCZOS)
            
            black_variations = {
                "pure_black": (0, 0, 0, 255),
                "tech_black": (15, 15, 20, 255),  # Slightly blue-tinted black
                "carbon_black": (20, 20, 20, 255),  # Deep charcoal
                "space_black": (5, 8, 15, 255)   # Deep space blue-black
            }
            
            results = []
            
            for bg_name, bg_color in black_variations.items():
                print(f"🎨 Creating {bg_name} background...")
                
                # Create black background
                black_bg = Image.new("RGBA", target_size, bg_color)
                
                # Composite transparent image on black background
                final_image = Image.alpha_composite(black_bg, transparent_img)
                
                # Convert to RGB for final save
                final_rgb = Image.new("RGB", target_size, bg_color[:3])
                final_rgb.paste(final_image, mask=final_image)
                
                # Add subtle futuristic enhancement
                enhancer = ImageEnhance.Contrast(final_rgb)
                final_rgb = enhancer.enhance(1.1)  # Slight contrast boost
                
                enhancer = ImageEnhance.Sharpness(final_rgb)
                final_rgb = enhancer.enhance(1.05)  # Slight sharpening
                
                # Save result
                timestamp = int(time.time())
                result_path = self.output_dir / f"futuristic_{bg_name}_face_{timestamp}.png"
                final_rgb.save(result_path, "PNG", optimize=True)
                
                results.append({
                    "background": bg_name,
                    "path": result_path
                })
                
                print(f"✅ {bg_name} version saved: {result_path}")
            
            return results
            
        except Exception as e:
            print(f"❌ Black background creation error: {e}")
            return None
    
    def generate_futuristic_skeleton(self, face_path):
        """Generate futuristic high-tech skeleton"""
        
        print("🦴 GENERATING FUTURISTIC SKELETON")
        print("🎯 Style: High-tech, futuristic, sci-fi")
        print("🔬 Method: Advanced AI skeleton generation")
        print("📸 Source: Black background face")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 Generating futuristic skeleton...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "futuristic skull anatomy, high-tech skeleton visualization, cyberpunk bone structure, digital skull interface, holographic bones, sci-fi medical imaging, advanced anatomical display, glowing white bones, black background, futuristic medical technology, digital x-ray style",
                        "negative_prompt": "horror, scary, gore, disturbing, evil, death, creepy, halloween, zombie, ghost, old-fashioned, vintage, realistic photography",
                        "strength": 0.40,  # Higher strength for more futuristic transformation
                        "num_inference_steps": 35,
                        "guidance_scale": 8.0,
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Futuristic skeleton generation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        face_name = face_path.stem
                        skeleton_path = self.output_dir / f"futuristic_skeleton_{face_name}_{timestamp}.png"
                        
                        with open(skeleton_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Futuristic skeleton saved: {skeleton_path}")
                        return skeleton_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No skeleton output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Futuristic skeleton generation error: {e}")
            return None
    
    def create_futuristic_half_composite(self, face_path, skeleton_path):
        """Create futuristic half-face + half-skeleton composite"""
        
        print("🎨 CREATING FUTURISTIC HALF COMPOSITE")
        print("🎯 Face (left) + Skeleton (right) = Futuristic campaign image")
        print("🔬 Style: High-tech, modern, sci-fi")
        print()
        
        try:
            # Load images
            face_img = Image.open(face_path).convert("RGBA")
            skeleton_img = Image.open(skeleton_path).convert("RGBA")
            
            # Ensure same size
            target_size = (1024, 1024)
            face_img = face_img.resize(target_size, Image.Resampling.LANCZOS)
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            print("🚀 Creating futuristic composite...")
            
            # Create composite with black background
            composite = Image.new("RGBA", target_size, (0, 0, 0, 255))
            
            # Left half: Enhanced face
            left_half = face_img.crop((0, 0, target_size[0] // 2, target_size[1]))
            composite.paste(left_half, (0, 0))
            
            # Right half: Futuristic skeleton
            right_half = skeleton_img.crop((target_size[0] // 2, 0, target_size[0], target_size[1]))
            composite.paste(right_half, (target_size[0] // 2, 0))
            
            # Add futuristic center line effect
            blend_width = 12  # Slightly wider for futuristic effect
            center_x = target_size[0] // 2
            
            # Create smooth transition with subtle glow effect
            for x in range(max(0, center_x - blend_width), min(target_size[0], center_x + blend_width)):
                alpha = abs(x - center_x) / blend_width
                
                for y in range(target_size[1]):
                    if x < center_x:
                        # Face side - fade to skeleton
                        face_pixel = face_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(f * alpha + s * (1 - alpha)) for f, s in zip(face_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
                    else:
                        # Skeleton side - fade to face
                        face_pixel = face_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(s * alpha + f * (1 - alpha)) for f, s in zip(face_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
            
            # Convert to RGB and enhance for futuristic look
            final_composite = Image.new("RGB", target_size, (0, 0, 0))
            final_composite.paste(composite, mask=composite)
            
            # Add futuristic enhancement
            enhancer = ImageEnhance.Contrast(final_composite)
            final_composite = enhancer.enhance(1.15)  # Higher contrast for futuristic look
            
            enhancer = ImageEnhance.Sharpness(final_composite)
            final_composite = enhancer.enhance(1.1)  # Sharper for high-tech appearance
            
            # Save final futuristic composite
            timestamp = int(time.time())
            face_bg_name = face_path.stem.split('_')[1]  # Extract background type
            composite_path = self.output_dir / f"FUTURISTIC_CAMPAIGN_{face_bg_name}_black_{timestamp}.png"
            final_composite.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ Futuristic composite created!")
            print(f"📁 FUTURISTIC CAMPAIGN READY: {composite_path}")
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Futuristic composite creation error: {e}")
            return None
    
    def create_complete_futuristic_campaign(self):
        """Create complete futuristic black background campaign"""
        
        print("🖤" + "="*70 + "🖤")
        print("🎊        FUTURISTIC BLACK BACKGROUND CAMPAIGN        🎊")
        print("🎯        High-Tech Face + Futuristic Skeleton        🎯")
        print("🔬        Perfect for Modern Anti-Racism Campaign     🔬")
        print("🖤" + "="*70 + "🖤")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        # Step 1: Create black background faces
        print("STEP 1: Create Futuristic Black Background Faces")
        print("-" * 50)
        black_faces = self.create_futuristic_black_background_face()
        if not black_faces:
            print("❌ Black background creation failed")
            return None
        
        print()
        
        # Step 2: Create futuristic skeleton composites
        print("STEP 2: Create Futuristic Skeleton Composites")
        print("-" * 45)
        
        final_results = []
        
        for face_version in black_faces:
            bg_name = face_version["background"]
            face_path = face_version["path"]
            
            print(f"\n🎨 Processing {bg_name} version...")
            
            # Generate futuristic skeleton
            skeleton_path = self.generate_futuristic_skeleton(face_path)
            if skeleton_path:
                # Create final futuristic composite
                composite_path = self.create_futuristic_half_composite(face_path, skeleton_path)
                if composite_path:
                    final_results.append({
                        "background": bg_name,
                        "face": face_path,
                        "skeleton": skeleton_path,
                        "composite": composite_path
                    })
            
            time.sleep(3)  # Rate limiting
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊      FUTURISTIC BLACK CAMPAIGN COMPLETE!           🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Futuristic campaign versions created: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"🖤 Version {i}: {result['background'].replace('_', ' ').title()}")
                print(f"   📁 Final composite: {result['composite'].name}")
                print()
            
            print("🚀 FUTURISTIC CAMPAIGN FEATURES:")
            print("✅ Black background - High-tech, modern appearance")
            print("✅ Enhanced face - Real-ESRGAN quality improvement")
            print("✅ Futuristic skeleton - Sci-fi, holographic style")
            print("✅ Perfect split - Half face, half skeleton")
            print("✅ Campaign ready - Web, social media, professional use")
            print()
            print("🎯 PERFECT FOR:")
            print("• Modern anti-racism campaigns")
            print("• High-tech educational content")
            print("• Futuristic social media presence")
            print("• Professional diversity initiatives")
            
            return final_results
        else:
            print("\n❌ No successful futuristic versions created")
            return None

def main():
    """Main function"""
    
    creator = FuturisticBlackCampaign()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete futuristic campaign
            creator.create_complete_futuristic_campaign()
        elif command == "face":
            # Black background face only
            creator.create_futuristic_black_background_face()
        else:
            print("❌ Unknown command")
    else:
        print("🖤 Futuristic Black Background Campaign Creator")
        print("🎯 High-tech campaign for 'Beneath the Surface'")
        print()
        print("Commands:")
        print("  python futuristic_black_campaign.py create  # Create complete futuristic campaign")
        print("  python futuristic_black_campaign.py face    # Black background face only")
        print()
        print("🎯 Goal: Modern, high-tech campaign with black background and futuristic skeleton")

if __name__ == "__main__":
    main()
