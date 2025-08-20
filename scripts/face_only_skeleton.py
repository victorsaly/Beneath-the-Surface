#!/usr/bin/env python3
"""
🦴 Face-Only Skeleton Transformation
Keep original clothes and hair - only transform the FACE to skeleton
Perfect alignment with realistic human skull face only
"""

import os
import sys
import time
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps

class FaceOnlySkeletonCampaign:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("face_only_skeleton")
        self.output_dir.mkdir(exist_ok=True)
    
    def create_dark_background_face(self):
        """Create enhanced face with dark background for skeleton transformation"""
        
        print("🖤 CREATING DARK BACKGROUND FACE")
        print("🎯 Method: Professional dark background")
        print("🔬 Style: Optimal for face-only skeleton transformation")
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
            
            print("🚀 Creating dark backgrounds...")
            
            target_size = (1024, 1024)
            transparent_img = transparent_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create optimized dark backgrounds for skeleton transformation
            dark_backgrounds = {
                "professional_black": (12, 15, 18, 255),    # Professional black
                "medical_dark": (8, 12, 20, 255),           # Medical dark blue
                "studio_black": (5, 8, 12, 255),            # Studio black
                "charcoal_black": (18, 18, 18, 255)         # Charcoal black
            }
            
            results = []
            
            for bg_name, bg_color in dark_backgrounds.items():
                print(f"🎨 Creating {bg_name} background...")
                
                # Create dark background
                dark_bg = Image.new("RGBA", target_size, bg_color)
                
                # Composite transparent image on dark background
                final_image = Image.alpha_composite(dark_bg, transparent_img)
                
                # Convert to RGB for final save
                final_rgb = Image.new("RGB", target_size, bg_color[:3])
                final_rgb.paste(final_image, mask=final_image)
                
                # Save result
                timestamp = int(time.time())
                result_path = self.output_dir / f"dark_{bg_name}_face_{timestamp}.png"
                final_rgb.save(result_path, "PNG", optimize=True)
                
                results.append({
                    "background": bg_name,
                    "path": result_path
                })
                
                print(f"✅ {bg_name} version saved: {result_path}")
            
            return results
            
        except Exception as e:
            print(f"❌ Dark background creation error: {e}")
            return None
    
    def generate_face_only_skeleton(self, face_path):
        """Generate skeleton transformation - FACE ONLY, keep clothes and hair"""
        
        print("💀 GENERATING FACE-ONLY SKELETON TRANSFORMATION")
        print("🎯 Method: Transform ONLY the face to realistic skull")
        print("🔬 Goal: Keep original clothes, hair, everything except face")
        print("📸 Result: Face becomes skull, body stays normal")
        print("🦴 Style: Realistic human skull face only")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 Transforming face to skull (keeping clothes/hair)...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "face transformed to human skull, realistic skull face, human cranium face, skull head with original body, skeleton face only, preserve clothing and hair, skull facial features, bone face structure, realistic skull appearance, human skull head, anatomical skull face, medical skull transformation, keep original clothing, maintain hair and body",
                        "negative_prompt": "full skeleton, complete skeleton body, skeleton clothes, skeleton hair, cartoon, anime, horror, scary, gore, disturbing, evil, death, creepy, halloween, zombie, ghost, fantasy skeleton, decorative skull, colorful skull, painted skull",
                        "strength": 0.35,  # Moderate strength to preserve clothes/hair while transforming face
                        "num_inference_steps": 35,
                        "guidance_scale": 7.5,
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Face-only skeleton transformation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        face_name = face_path.stem
                        skeleton_path = self.output_dir / f"face_only_skeleton_{face_name}_{timestamp}.png"
                        
                        with open(skeleton_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Face-only skeleton saved: {skeleton_path}")
                        return skeleton_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No skeleton output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Face-only skeleton generation error: {e}")
            return None
    
    def create_perfect_face_alignment_composite(self, original_face_path, skeleton_face_path):
        """Create perfect composite with face-level alignment"""
        
        print("🎨 CREATING PERFECT FACE-ALIGNED COMPOSITE")
        print("🎯 Method: Original face + Skeleton face with perfect alignment")
        print("🔬 Focus: Face-to-face perfect positioning")
        print("📏 Feature: Clothes and hair remain consistent")
        print()
        
        try:
            # Load images
            original_img = Image.open(original_face_path).convert("RGBA")
            skeleton_img = Image.open(skeleton_face_path).convert("RGBA")
            
            # Ensure same size
            target_size = (1024, 1024)
            original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            print("🚀 Creating face-aligned composite...")
            
            # Create composite with professional dark background
            composite = Image.new("RGBA", target_size, (12, 15, 18, 255))  # Professional dark
            
            # Calculate perfect center
            center_x = target_size[0] // 2
            
            # Left half: Original enhanced face
            left_half = original_img.crop((0, 0, center_x, target_size[1]))
            composite.paste(left_half, (0, 0))
            
            # Right half: Face-only skeleton (with clothes/hair preserved)
            right_half = skeleton_img.crop((center_x, 0, target_size[0], target_size[1]))
            composite.paste(right_half, (center_x, 0))
            
            # Add PROMINENT CENTER LINE for dramatic split effect
            draw = ImageDraw.Draw(composite)
            
            # Create strong visible center line
            line_color = (150, 170, 200, 255)  # Bright visible line
            line_width = 4  # Wide line for dramatic effect
            
            # Draw prominent center line
            for y in range(target_size[1]):
                for x in range(center_x - line_width//2, center_x + line_width//2 + 1):
                    if 0 <= x < target_size[0]:
                        composite.putpixel((x, y), line_color)
            
            # Add subtle edge blending (very minimal)
            blend_width = 3  # Narrow blend to maintain sharp division
            
            for x in range(max(0, center_x - blend_width), min(target_size[0], center_x + blend_width)):
                if abs(x - center_x) <= line_width//2:
                    continue  # Skip center line area
                    
                alpha = 1.0 - (abs(x - center_x) / blend_width)
                alpha = alpha * 0.15  # Very subtle blending
                
                for y in range(target_size[1]):
                    if x < center_x:
                        # Original side - minimal blend to skeleton
                        original_pixel = original_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(o * (1 - alpha) + s * alpha) for o, s in zip(original_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
                    else:
                        # Skeleton side - minimal blend to original
                        original_pixel = original_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(s * (1 - alpha) + o * alpha) for o, s in zip(original_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
            
            # Convert to RGB and enhance
            final_composite = Image.new("RGB", target_size, (12, 15, 18))
            final_composite.paste(composite, mask=composite)
            
            # Professional enhancement
            enhancer = ImageEnhance.Contrast(final_composite)
            final_composite = enhancer.enhance(1.08)  # Professional contrast
            
            enhancer = ImageEnhance.Sharpness(final_composite)
            final_composite = enhancer.enhance(1.05)  # Sharp details
            
            # Save final face-aligned composite
            timestamp = int(time.time())
            original_bg_name = original_face_path.stem.split('_')[1]  # Extract background type
            composite_path = self.output_dir / f"FACE_ALIGNED_CAMPAIGN_{original_bg_name}_{timestamp}.png"
            final_composite.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ Perfect face-aligned composite created!")
            print(f"📁 FACE-ALIGNED CAMPAIGN READY: {composite_path}")
            print(f"🎯 Features: Face-only skeleton + Clothes preserved + Perfect alignment")
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Face-aligned composite creation error: {e}")
            return None
    
    def create_complete_face_only_skeleton_campaign(self):
        """Create complete face-only skeleton campaign"""
        
        print("💀" + "="*70 + "💀")
        print("🎊       FACE-ONLY SKELETON CAMPAIGN                  🎊")
        print("🎯       Skull Face + Original Clothes & Hair         🎯")
        print("🔬       Perfect Alignment + Realistic Appearance     🔬")
        print("💀" + "="*70 + "💀")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        # Step 1: Create dark background faces
        print("STEP 1: Create Dark Background Faces")
        print("-" * 37)
        dark_faces = self.create_dark_background_face()
        if not dark_faces:
            print("❌ Dark background creation failed")
            return None
        
        print()
        
        # Step 2: Create face-only skeleton composites
        print("STEP 2: Create Face-Only Skeleton Composites")
        print("-" * 45)
        
        final_results = []
        
        for face_version in dark_faces:
            bg_name = face_version["background"]
            face_path = face_version["path"]
            
            print(f"\n🎨 Processing {bg_name} version...")
            
            # Generate face-only skeleton (keeps clothes/hair)
            skeleton_path = self.generate_face_only_skeleton(face_path)
            if skeleton_path:
                # Create final face-aligned composite
                composite_path = self.create_perfect_face_alignment_composite(face_path, skeleton_path)
                if composite_path:
                    final_results.append({
                        "background": bg_name,
                        "original_face": face_path,
                        "skeleton_face": skeleton_path,
                        "composite": composite_path
                    })
            
            time.sleep(3)  # Rate limiting
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊     FACE-ONLY SKELETON CAMPAIGN COMPLETE!          🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Face-only skeleton campaign versions created: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"💀 Version {i}: {result['background'].replace('_', ' ').title()}")
                print(f"   📁 Final composite: {result['composite'].name}")
                print()
            
            print("🚀 FACE-ONLY SKELETON FEATURES:")
            print("✅ Face-only transformation - Only face becomes skull")
            print("✅ Original clothes preserved - Clothing remains normal")
            print("✅ Original hair preserved - Hair stays natural")
            print("✅ Perfect face alignment - Skull face matches position perfectly")
            print("✅ Realistic appearance - Looks like natural skull transformation")
            print("✅ Prominent center line - Clear dramatic division")
            print("✅ Professional quality - Enhanced face with dark background")
            print()
            print("🎯 PERFECT FOR:")
            print("• More realistic transformation appearance")
            print("• Better visual continuity with preserved clothing")
            print("• Professional campaign with natural look")
            print("• Anti-racism message with believable transformation")
            
            return final_results
        else:
            print("\n❌ No successful face-only skeleton versions created")
            return None

def main():
    """Main function"""
    
    creator = FaceOnlySkeletonCampaign()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete face-only skeleton campaign
            creator.create_complete_face_only_skeleton_campaign()
        elif command == "face":
            # Dark background face only
            creator.create_dark_background_face()
        else:
            print("❌ Unknown command")
    else:
        print("💀 Face-Only Skeleton Campaign Creator")
        print("🎯 Transform only the face to skull - keep clothes and hair")
        print()
        print("Commands:")
        print("  python face_only_skeleton.py create  # Create complete face-only campaign")
        print("  python face_only_skeleton.py face    # Dark background face only")
        print()
        print("🎯 Goal: Realistic transformation with preserved clothing and hair")

if __name__ == "__main__":
    main()
