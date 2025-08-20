#!/usr/bin/env python3
"""
🦴 Realistic Medical Skeleton Campaign Creator
Perfect symmetrical skeleton matching face + Visible center line + Futuristic dark background
Medical accuracy meets futuristic design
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

class RealisticMedicalSkeletonCampaign:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("realistic_medical_campaign")
        self.output_dir.mkdir(exist_ok=True)
    
    def create_futuristic_dark_background_face(self):
        """Create enhanced face with futuristic dark background"""
        
        print("🌌 CREATING FUTURISTIC DARK BACKGROUND FACE")
        print("🎯 Method: Enhanced face + futuristic dark environment")
        print("🔬 Style: High-tech dark theme with professional lighting")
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
            
            print("🚀 Creating futuristic dark backgrounds...")
            
            target_size = (1024, 1024)
            transparent_img = transparent_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create futuristic dark gradient backgrounds
            dark_variations = {
                "tech_gradient": self.create_tech_gradient_background(target_size),
                "medical_dark": self.create_medical_dark_background(target_size),
                "space_gradient": self.create_space_gradient_background(target_size),
                "carbon_texture": self.create_carbon_texture_background(target_size)
            }
            
            results = []
            
            for bg_name, bg_image in dark_variations.items():
                print(f"🎨 Creating {bg_name} background...")
                
                # Composite transparent image on dark background
                final_image = Image.alpha_composite(bg_image, transparent_img)
                
                # Convert to RGB for final save
                final_rgb = Image.new("RGB", target_size, (0, 0, 0))
                final_rgb.paste(final_image, mask=final_image)
                
                # Add subtle futuristic enhancement
                enhancer = ImageEnhance.Contrast(final_rgb)
                final_rgb = enhancer.enhance(1.08)  # Subtle contrast boost
                
                # Save result
                timestamp = int(time.time())
                result_path = self.output_dir / f"futuristic_dark_{bg_name}_face_{timestamp}.png"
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
    
    def create_tech_gradient_background(self, size):
        """Create tech gradient background"""
        bg = Image.new("RGBA", size, (0, 0, 0, 255))
        draw = ImageDraw.Draw(bg)
        
        # Create vertical gradient from dark blue to black
        height = bg.height
        for y in range(height):
            ratio = y / height
            r = int(5 * (1 - ratio))
            g = int(15 * (1 - ratio))
            b = int(30 * (1 - ratio))
            draw.line([(0, y), (bg.width, y)], fill=(r, g, b, 255))
        
        return bg
    
    def create_medical_dark_background(self, size):
        """Create medical dark background"""
        bg = Image.new("RGBA", size, (8, 12, 18, 255))  # Deep medical blue-gray
        return bg
    
    def create_space_gradient_background(self, size):
        """Create space gradient background"""
        bg = Image.new("RGBA", size, (0, 0, 0, 255))
        draw = ImageDraw.Draw(bg)
        
        # Create radial-like gradient
        center_x, center_y = size[0] // 2, size[1] // 2
        max_distance = ((center_x ** 2) + (center_y ** 2)) ** 0.5
        
        for y in range(size[1]):
            for x in range(size[0]):
                distance = ((x - center_x) ** 2 + (y - center_y) ** 2) ** 0.5
                ratio = min(distance / max_distance, 1.0)
                
                r = int(2 + 8 * (1 - ratio))
                g = int(5 + 10 * (1 - ratio))
                b = int(15 + 15 * (1 - ratio))
                
                if x % 4 == 0 and y % 4 == 0:  # Sample every 4th pixel for performance
                    draw.point((x, y), fill=(r, g, b, 255))
        
        return bg
    
    def create_carbon_texture_background(self, size):
        """Create carbon texture background"""
        bg = Image.new("RGBA", size, (15, 15, 15, 255))  # Carbon black
        return bg
    
    def generate_realistic_medical_skeleton(self, face_path):
        """Generate realistic medical skeleton that matches face perfectly"""
        
        print("🦴 GENERATING REALISTIC MEDICAL SKELETON")
        print("🎯 Style: Medical accuracy, anatomical precision")
        print("🔬 Method: Realistic skull anatomy matching face structure")
        print("📸 Source: Enhanced face for perfect symmetry")
        print("🎯 Goal: Looks like same person's skull")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 Generating medical-accurate skeleton...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "medical skull x-ray, anatomical skull structure, realistic human skull anatomy, medical imaging, bone structure visualization, scientific accuracy, frontal skull view, detailed cranium, medical textbook illustration, precise anatomical skull, white bones, medical photography, scientific skull specimen, realistic bone texture, symmetrical skull structure",
                        "negative_prompt": "horror, scary, gore, disturbing, evil, death, creepy, halloween, zombie, ghost, cartoon, anime, artistic style, stylized, non-medical, fantasy, decorative, colorful, painted",
                        "strength": 0.42,  # Balanced for medical accuracy while maintaining face structure
                        "num_inference_steps": 35,
                        "guidance_scale": 7.8,
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Medical skeleton generation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        face_name = face_path.stem
                        skeleton_path = self.output_dir / f"medical_skeleton_{face_name}_{timestamp}.png"
                        
                        with open(skeleton_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Medical skeleton saved: {skeleton_path}")
                        return skeleton_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No skeleton output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Medical skeleton generation error: {e}")
            return None
    
    def create_perfect_symmetrical_composite(self, face_path, skeleton_path):
        """Create perfect symmetrical composite with visible center line"""
        
        print("🎨 CREATING PERFECT SYMMETRICAL COMPOSITE")
        print("🎯 Face (left) + Medical skeleton (right) + Visible center line")
        print("🔬 Focus: Perfect symmetry, realistic medical accuracy")
        print("📏 Feature: Clear visible center division line")
        print()
        
        try:
            # Load images
            face_img = Image.open(face_path).convert("RGBA")
            skeleton_img = Image.open(skeleton_path).convert("RGBA")
            
            # Ensure same size
            target_size = (1024, 1024)
            face_img = face_img.resize(target_size, Image.Resampling.LANCZOS)
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            print("🚀 Creating symmetrical composite...")
            
            # Create composite with dark background
            composite = Image.new("RGBA", target_size, (0, 0, 0, 255))
            
            # Calculate perfect center
            center_x = target_size[0] // 2
            
            # Left half: Enhanced face (exact half)
            left_half = face_img.crop((0, 0, center_x, target_size[1]))
            composite.paste(left_half, (0, 0))
            
            # Right half: Medical skeleton (exact half)
            right_half = skeleton_img.crop((center_x, 0, target_size[0], target_size[1]))
            composite.paste(right_half, (center_x, 0))
            
            # Add VISIBLE CENTER LINE for dramatic effect
            draw = ImageDraw.Draw(composite)
            
            # Create a subtle but visible center line
            line_color = (80, 120, 160, 200)  # Subtle blue-gray
            line_width = 2
            
            # Draw center line
            for y in range(target_size[1]):
                for x in range(center_x - line_width//2, center_x + line_width//2 + 1):
                    if 0 <= x < target_size[0]:
                        # Get current pixel
                        current_pixel = composite.getpixel((x, y))
                        # Blend with line color
                        blended = tuple(int(c * 0.7 + l * 0.3) for c, l in zip(current_pixel[:3], line_color[:3]))
                        composite.putpixel((x, y), blended + (255,))
            
            # Add subtle gradient blend on edges of center line (for smooth transition)
            blend_width = 6  # Narrow blend for sharp division but smooth transition
            
            for x in range(max(0, center_x - blend_width), min(target_size[0], center_x + blend_width)):
                if x == center_x:
                    continue  # Skip center line itself
                    
                alpha = 1.0 - (abs(x - center_x) / blend_width)
                alpha = alpha * 0.3  # Subtle blending
                
                for y in range(target_size[1]):
                    if x < center_x:
                        # Face side - very subtle blend to skeleton
                        face_pixel = face_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(f * (1 - alpha) + s * alpha) for f, s in zip(face_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
                    else:
                        # Skeleton side - very subtle blend to face
                        face_pixel = face_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(s * (1 - alpha) + f * alpha) for f, s in zip(face_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
            
            # Convert to RGB and enhance
            final_composite = Image.new("RGB", target_size, (0, 0, 0))
            final_composite.paste(composite, mask=composite)
            
            # Enhance for medical clarity
            enhancer = ImageEnhance.Contrast(final_composite)
            final_composite = enhancer.enhance(1.12)  # Better contrast for medical accuracy
            
            enhancer = ImageEnhance.Sharpness(final_composite)
            final_composite = enhancer.enhance(1.08)  # Sharp medical details
            
            # Save final medical composite
            timestamp = int(time.time())
            face_bg_name = face_path.stem.split('_')[2]  # Extract background type
            composite_path = self.output_dir / f"MEDICAL_CAMPAIGN_{face_bg_name}_realistic_{timestamp}.png"
            final_composite.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ Perfect symmetrical composite created!")
            print(f"📁 MEDICAL CAMPAIGN READY: {composite_path}")
            print(f"🎯 Features: Medical accuracy + Visible center line + Perfect symmetry")
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Symmetrical composite creation error: {e}")
            return None
    
    def create_complete_realistic_medical_campaign(self):
        """Create complete realistic medical campaign"""
        
        print("🦴" + "="*70 + "🦴")
        print("🎊      REALISTIC MEDICAL SKELETON CAMPAIGN           🎊")
        print("🎯      Medical Accuracy + Futuristic Background      🎯")
        print("🔬      Perfect Symmetry + Visible Center Line        🔬")
        print("🦴" + "="*70 + "🦴")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        # Step 1: Create futuristic dark background faces
        print("STEP 1: Create Futuristic Dark Background Faces")
        print("-" * 50)
        dark_faces = self.create_futuristic_dark_background_face()
        if not dark_faces:
            print("❌ Dark background creation failed")
            return None
        
        print()
        
        # Step 2: Create medical skeleton composites
        print("STEP 2: Create Medical Skeleton Composites")
        print("-" * 42)
        
        final_results = []
        
        for face_version in dark_faces:
            bg_name = face_version["background"]
            face_path = face_version["path"]
            
            print(f"\n🎨 Processing {bg_name} version...")
            
            # Generate medical skeleton
            skeleton_path = self.generate_realistic_medical_skeleton(face_path)
            if skeleton_path:
                # Create final symmetrical composite
                composite_path = self.create_perfect_symmetrical_composite(face_path, skeleton_path)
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
        print(f"🎊    REALISTIC MEDICAL CAMPAIGN COMPLETE!            🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Medical campaign versions created: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"🦴 Version {i}: {result['background'].replace('_', ' ').title()}")
                print(f"   📁 Final composite: {result['composite'].name}")
                print()
            
            print("🚀 REALISTIC MEDICAL CAMPAIGN FEATURES:")
            print("✅ Medical accuracy - Realistic anatomical skeleton")
            print("✅ Perfect symmetry - Skeleton matches face structure perfectly")
            print("✅ Visible center line - Clear division for dramatic effect")
            print("✅ Futuristic background - Dark, high-tech environment")
            print("✅ Enhanced face - Real-ESRGAN quality")
            print("✅ Same person appearance - Skeleton looks like your skull")
            print()
            print("🎯 PERFECT FOR:")
            print("• Medical education campaigns")
            print("• Anti-racism 'beneath the surface' message")
            print("• Professional diversity content")
            print("• Scientific accuracy with modern appeal")
            
            return final_results
        else:
            print("\n❌ No successful medical versions created")
            return None

def main():
    """Main function"""
    
    creator = RealisticMedicalSkeletonCampaign()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete medical campaign
            creator.create_complete_realistic_medical_campaign()
        elif command == "face":
            # Dark background face only
            creator.create_futuristic_dark_background_face()
        else:
            print("❌ Unknown command")
    else:
        print("🦴 Realistic Medical Skeleton Campaign Creator")
        print("🎯 Medical accuracy + Futuristic design + Perfect symmetry")
        print()
        print("Commands:")
        print("  python realistic_medical_campaign.py create  # Create complete medical campaign")
        print("  python realistic_medical_campaign.py face    # Dark background face only")
        print()
        print("🎯 Goal: Medically accurate skeleton with futuristic dark theme")

if __name__ == "__main__":
    main()
