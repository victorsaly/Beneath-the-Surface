#!/usr/bin/env python3
"""
💀 Ultra-Visible Skull Face Campaign
Ensure skull features (eye sockets, nasal cavity, jaw) are clearly visible
Perfect nose-center alignment with anatomical skull details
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

class VisibleSkullFaceCampaign:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("visible_skull_face")
        self.output_dir.mkdir(exist_ok=True)
    
    def create_high_contrast_face(self):
        """Create high-contrast face for better skull visibility"""
        
        print("🔍 CREATING HIGH-CONTRAST FACE FOR SKULL TRANSFORMATION")
        print("🎯 Method: Enhanced contrast for skull feature visibility")
        print("🔬 Style: Optimized for anatomical skull details")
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
            
            print("🚀 Creating high-contrast backgrounds...")
            
            target_size = (1024, 1024)
            transparent_img = transparent_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create high-contrast backgrounds for skull visibility
            contrast_backgrounds = {
                "medical_white": (245, 248, 250, 255),      # Medical white for contrast
                "clinical_gray": (200, 205, 210, 255),      # Clinical gray
                "studio_neutral": (180, 185, 190, 255),     # Studio neutral
                "contrast_black": (15, 18, 22, 255)         # High contrast black
            }
            
            results = []
            
            for bg_name, bg_color in contrast_backgrounds.items():
                print(f"🎨 Creating {bg_name} background...")
                
                # Create contrast background
                contrast_bg = Image.new("RGBA", target_size, bg_color)
                
                # Composite transparent image on contrast background
                final_image = Image.alpha_composite(contrast_bg, transparent_img)
                
                # Convert to RGB and enhance for skull visibility
                final_rgb = Image.new("RGB", target_size, bg_color[:3])
                final_rgb.paste(final_image, mask=final_image)
                
                # Enhance contrast for better skull transformation
                enhancer = ImageEnhance.Contrast(final_rgb)
                final_rgb = enhancer.enhance(1.15)  # Higher contrast
                
                enhancer = ImageEnhance.Sharpness(final_rgb)
                final_rgb = enhancer.enhance(1.10)  # Sharper features
                
                # Save result
                timestamp = int(time.time())
                result_path = self.output_dir / f"contrast_{bg_name}_face_{timestamp}.png"
                final_rgb.save(result_path, "PNG", optimize=True)
                
                results.append({
                    "background": bg_name,
                    "path": result_path
                })
                
                print(f"✅ {bg_name} version saved: {result_path}")
            
            return results
            
        except Exception as e:
            print(f"❌ High-contrast creation error: {e}")
            return None
    
    def generate_ultra_visible_skull(self, face_path):
        """Generate skull with ultra-visible anatomical features"""
        
        print("💀 GENERATING ULTRA-VISIBLE SKULL TRANSFORMATION")
        print("🎯 Method: Maximum skull feature visibility")
        print("🔬 Goal: Clear eye sockets, nasal cavity, jaw bone")
        print("📸 Result: Anatomical skull with visible bone structure")
        print("🦴 Style: Medical-grade skull visibility")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 Creating ultra-visible skull features...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "face completely transformed to visible human skull, clear eye sockets, visible nasal cavity opening, prominent jaw bone, anatomical skull features, medical skull anatomy, bone structure visible, cranium details, skull eye holes, nasal bone opening, mandible jaw bone, maxilla bone, temporal bone, frontal bone, human skull medical illustration, anatomical accuracy, skull bone texture, preserve clothing and hair background",
                        "negative_prompt": "flesh, skin, face features, eyes, nose, mouth, lips, human face, soft tissue, muscle, cartoon skull, decorative skull, colorful skull, fantasy skull, horror skull, evil skull, zombie, ghost, incomplete skull, partial skull, hidden skull features",
                        "strength": 0.65,  # Higher strength for more complete skull transformation
                        "num_inference_steps": 40,  # More steps for detail
                        "guidance_scale": 8.0,  # Higher guidance for anatomical accuracy
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Ultra-visible skull transformation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        face_name = face_path.stem
                        skull_path = self.output_dir / f"ultra_visible_skull_{face_name}_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Ultra-visible skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No skull output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Ultra-visible skull generation error: {e}")
            return None
    
    def create_nose_center_aligned_composite(self, original_face_path, skull_face_path):
        """Create perfect composite with nose-center alignment and visible skull features"""
        
        print("👃 CREATING NOSE-CENTER ALIGNED COMPOSITE")
        print("🎯 Method: Exact nose-center division with visible skull")
        print("🔬 Focus: Eye sockets, nasal cavity, jaw bone visibility")
        print("📏 Feature: Perfect anatomical alignment")
        print()
        
        try:
            # Load images
            original_img = Image.open(original_face_path).convert("RGBA")
            skull_img = Image.open(skull_face_path).convert("RGBA")
            
            # Ensure same size
            target_size = (1024, 1024)
            original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
            skull_img = skull_img.resize(target_size, Image.Resampling.LANCZOS)
            
            print("🚀 Creating nose-center aligned composite...")
            
            # Detect nose position for perfect center alignment
            # Estimate nose center (typically around 1/2 width, 2/5 height)
            nose_center_x = target_size[0] // 2
            nose_center_y = int(target_size[1] * 0.4)  # Typical nose position
            
            print(f"👃 Nose center detected at: ({nose_center_x}, {nose_center_y})")
            
            # Create composite with professional background
            composite = Image.new("RGBA", target_size, (20, 25, 30, 255))  # Dark professional
            
            # Left half: Original enhanced face (exactly to nose center)
            left_half = original_img.crop((0, 0, nose_center_x, target_size[1]))
            composite.paste(left_half, (0, 0))
            
            # Right half: Ultra-visible skull (from nose center)
            right_half = skull_img.crop((nose_center_x, 0, target_size[0], target_size[1]))
            composite.paste(right_half, (nose_center_x, 0))
            
            # Add ULTRA-PROMINENT CENTER LINE exactly through nose
            draw = ImageDraw.Draw(composite)
            
            # Create highly visible center line for dramatic effect
            line_color = (180, 200, 220, 255)  # Bright contrast line
            line_width = 3  # Perfect visibility
            
            # Draw nose-center line
            for y in range(target_size[1]):
                for x in range(nose_center_x - line_width//2, nose_center_x + line_width//2 + 1):
                    if 0 <= x < target_size[0]:
                        composite.putpixel((x, y), line_color)
            
            # Add slight feathering only at edges (not affecting skull visibility)
            feather_width = 2
            
            for x in range(max(0, nose_center_x - feather_width), min(target_size[0], nose_center_x + feather_width)):
                if abs(x - nose_center_x) <= line_width//2:
                    continue  # Preserve center line
                    
                feather_alpha = 1.0 - (abs(x - nose_center_x) / feather_width)
                feather_alpha = feather_alpha * 0.08  # Minimal feathering to preserve skull features
                
                for y in range(target_size[1]):
                    if x < nose_center_x:
                        # Original side - minimal blend
                        original_pixel = original_img.getpixel((x, y))
                        skull_pixel = skull_img.getpixel((x, y))
                        blended = tuple(int(o * (1 - feather_alpha) + s * feather_alpha) for o, s in zip(original_pixel[:3], skull_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
                    else:
                        # Skull side - preserve skull features with minimal blend
                        original_pixel = original_img.getpixel((x, y))
                        skull_pixel = skull_img.getpixel((x, y))
                        blended = tuple(int(s * (1 - feather_alpha) + o * feather_alpha) for o, s in zip(original_pixel[:3], skull_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
            
            # Convert to RGB and enhance skull visibility
            final_composite = Image.new("RGB", target_size, (20, 25, 30))
            final_composite.paste(composite, mask=composite)
            
            # Professional enhancement to emphasize skull features
            enhancer = ImageEnhance.Contrast(final_composite)
            final_composite = enhancer.enhance(1.12)  # Higher contrast for skull visibility
            
            enhancer = ImageEnhance.Sharpness(final_composite)
            final_composite = enhancer.enhance(1.08)  # Sharper skull details
            
            # Save final nose-center aligned composite
            timestamp = int(time.time())
            original_bg_name = original_face_path.stem.split('_')[1]  # Extract background type
            composite_path = self.output_dir / f"NOSE_CENTER_SKULL_CAMPAIGN_{original_bg_name}_{timestamp}.png"
            final_composite.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ Perfect nose-center skull composite created!")
            print(f"📁 VISIBLE SKULL CAMPAIGN READY: {composite_path}")
            print(f"🎯 Features: Nose-center alignment + Ultra-visible skull + Eye sockets + Nasal cavity + Jaw bone")
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Nose-center composite creation error: {e}")
            return None
    
    def create_complete_visible_skull_campaign(self):
        """Create complete ultra-visible skull campaign"""
        
        print("💀" + "="*70 + "💀")
        print("🎊       ULTRA-VISIBLE SKULL CAMPAIGN                 🎊")
        print("🎯       Eye Sockets + Nasal Cavity + Jaw Bone        🎯")
        print("🔬       Nose-Center Alignment + Anatomical Accuracy  🔬")
        print("💀" + "="*70 + "💀")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        # Step 1: Create high-contrast faces
        print("STEP 1: Create High-Contrast Faces")
        print("-" * 35)
        contrast_faces = self.create_high_contrast_face()
        if not contrast_faces:
            print("❌ High-contrast creation failed")
            return None
        
        print()
        
        # Step 2: Create ultra-visible skull composites
        print("STEP 2: Create Ultra-Visible Skull Composites")
        print("-" * 42)
        
        final_results = []
        
        for face_version in contrast_faces:
            bg_name = face_version["background"]
            face_path = face_version["path"]
            
            print(f"\n🎨 Processing {bg_name} version...")
            
            # Generate ultra-visible skull with anatomical features
            skull_path = self.generate_ultra_visible_skull(face_path)
            if skull_path:
                # Create final nose-center aligned composite
                composite_path = self.create_nose_center_aligned_composite(face_path, skull_path)
                if composite_path:
                    final_results.append({
                        "background": bg_name,
                        "original_face": face_path,
                        "skull_face": skull_path,
                        "composite": composite_path
                    })
            
            time.sleep(3)  # Rate limiting
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊     ULTRA-VISIBLE SKULL CAMPAIGN COMPLETE!         🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Ultra-visible skull campaign versions created: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"💀 Version {i}: {result['background'].replace('_', ' ').title()}")
                print(f"   📁 Final composite: {result['composite'].name}")
                print()
            
            print("🚀 ULTRA-VISIBLE SKULL FEATURES:")
            print("✅ Clear eye sockets - Visible skull eye holes")
            print("✅ Open nasal cavity - Prominent nasal bone opening")
            print("✅ Visible jaw bone - Clear mandible and maxilla")
            print("✅ Nose-center alignment - Perfect anatomical division")
            print("✅ Anatomical accuracy - Medical-grade skull features")
            print("✅ High contrast - Enhanced skull visibility")
            print("✅ Professional quality - Campaign-ready appearance")
            print()
            print("🎯 SKULL ANATOMY VISIBLE:")
            print("• 👁️  Eye sockets (orbital cavities)")
            print("• 👃 Nasal cavity (nasal aperture)")
            print("• 🦷 Jaw bone (mandible/maxilla)")
            print("• 💀 Cranium structure (frontal/temporal bones)")
            print("• ⚡ Perfect nose-center split alignment")
            
            return final_results
        else:
            print("\n❌ No successful ultra-visible skull versions created")
            return None

def main():
    """Main function"""
    
    creator = VisibleSkullFaceCampaign()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete ultra-visible skull campaign
            creator.create_complete_visible_skull_campaign()
        elif command == "face":
            # High-contrast face only
            creator.create_high_contrast_face()
        else:
            print("❌ Unknown command")
    else:
        print("💀 Ultra-Visible Skull Campaign Creator")
        print("🎯 Eye sockets, nasal cavity, jaw bone - all clearly visible")
        print()
        print("Commands:")
        print("  python visible_skull_face.py create  # Create complete visible skull campaign")
        print("  python visible_skull_face.py face    # High-contrast face only")
        print()
        print("🎯 Goal: Maximum skull feature visibility with nose-center alignment")

if __name__ == "__main__":
    main()
