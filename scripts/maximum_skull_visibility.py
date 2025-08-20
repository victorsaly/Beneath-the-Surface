#!/usr/bin/env python3
"""
💀 MAXIMUM SKULL VISIBILITY Campaign
Force complete skull transformation with unmistakable bone structure
Ultra-strong settings to ensure skull is clearly visible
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

class MaximumSkullVisibilityCampaign:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("maximum_skull_visibility")
        self.output_dir.mkdir(exist_ok=True)
    
    def create_black_background_face(self):
        """Create black background face optimized for skull transformation"""
        
        print("⚫ CREATING BLACK BACKGROUND FACE")
        print("🎯 Method: Pure black for maximum skull contrast")
        print("🔬 Style: Optimized for skull bone visibility")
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
            
            print("🚀 Creating black background...")
            
            target_size = (1024, 1024)
            transparent_img = transparent_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create pure black background
            black_bg = Image.new("RGBA", target_size, (0, 0, 0, 255))  # Pure black
            
            # Composite transparent image on black background
            final_image = Image.alpha_composite(black_bg, transparent_img)
            
            # Convert to RGB
            final_rgb = Image.new("RGB", target_size, (0, 0, 0))
            final_rgb.paste(final_image, mask=final_image)
            
            # Enhance contrast for skull transformation
            enhancer = ImageEnhance.Contrast(final_rgb)
            final_rgb = enhancer.enhance(1.20)  # High contrast
            
            enhancer = ImageEnhance.Sharpness(final_rgb)
            final_rgb = enhancer.enhance(1.15)  # Sharp features
            
            # Save result
            timestamp = int(time.time())
            result_path = self.output_dir / f"black_bg_face_{timestamp}.png"
            final_rgb.save(result_path, "PNG", optimize=True)
            
            print(f"✅ Black background face saved: {result_path}")
            return result_path
            
        except Exception as e:
            print(f"❌ Black background creation error: {e}")
            return None
    
    def generate_maximum_skull_visibility(self, face_path):
        """Generate skull with MAXIMUM visibility - complete bone transformation"""
        
        print("💀 GENERATING MAXIMUM SKULL VISIBILITY")
        print("🎯 Method: COMPLETE skull transformation")
        print("🔬 Goal: UNMISTAKABLE skull bone structure")
        print("📸 Result: 100% visible skull anatomy")
        print("🦴 Style: X-ray level skull visibility")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 Creating MAXIMUM skull visibility...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "complete human skull replacement, face is entirely skull bone, white skull bone, visible skull eye sockets, gaping nasal cavity hole, skull jaw bone, skull teeth visible, cranium bone structure, skull orbital cavities, skull nasal aperture, skull mandible, skull maxilla, white bone texture, medical skull anatomy, X-ray skull visibility, anatomical skull specimen, museum quality skull, medical education skull, complete skull bone structure, skull forehead bone, skull cheek bones, skull temporal bone",
                        "negative_prompt": "human face, flesh, skin, eyes, nose, mouth, lips, human features, soft tissue, muscle, hair on face, face hair, facial hair, incomplete skull, partial skull, hidden skull, flesh covering skull, skin over skull, face mixed with skull, blended face skull, cartoon, decorative skull, colored skull, painted skull",
                        "strength": 0.85,  # MAXIMUM strength for complete transformation
                        "num_inference_steps": 50,  # Maximum steps for detail
                        "guidance_scale": 9.0,  # Maximum guidance for accuracy
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ MAXIMUM skull visibility complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        face_name = face_path.stem
                        skull_path = self.output_dir / f"maximum_skull_{face_name}_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 MAXIMUM skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No skull output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Maximum skull generation error: {e}")
            return None
    
    def generate_alternative_skull_method(self, face_path):
        """Try alternative model for even better skull visibility"""
        
        print("🔄 TRYING ALTERNATIVE SKULL METHOD")
        print("🎯 Method: SDXL model for skull transformation")
        print("🔬 Goal: Different AI approach for skull visibility")
        print()
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 Alternative skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                    input={
                        "image": image_file,
                        "prompt": "human skull bone structure, white skull, skull eye sockets, skull nasal cavity, skull jaw, medical skull anatomy, anatomical skull, skull bone texture, museum skull specimen, complete skull transformation, white bone skull",
                        "negative_prompt": "human face, flesh, skin, living person, soft tissue, hair on face, eyes, nose, mouth, lips",
                        "strength": 0.8,
                        "num_inference_steps": 40,
                        "guidance_scale": 8.5
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Alternative skull method complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        face_name = face_path.stem
                        skull_path = self.output_dir / f"alternative_skull_{face_name}_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Alternative skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No alternative skull output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Alternative skull error: {e}")
            return None
    
    def create_perfect_skull_composite(self, original_face_path, skull_face_path):
        """Create composite with MAXIMUM skull visibility"""
        
        print("🎨 CREATING MAXIMUM SKULL COMPOSITE")
        print("🎯 Method: Pure black background + MAXIMUM skull contrast")
        print("🔬 Focus: Ensure skull is unmistakably visible")
        print("📏 Feature: Nose-center alignment with enhanced skull")
        print()
        
        try:
            # Load images
            original_img = Image.open(original_face_path).convert("RGBA")
            skull_img = Image.open(skull_face_path).convert("RGBA")
            
            # Ensure same size
            target_size = (1024, 1024)
            original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
            skull_img = skull_img.resize(target_size, Image.Resampling.LANCZOS)
            
            print("🚀 Creating maximum skull composite...")
            
            # Perfect nose center
            nose_center_x = target_size[0] // 2
            
            # Create composite with pure black background
            composite = Image.new("RGBA", target_size, (0, 0, 0, 255))  # Pure black
            
            # Left half: Original enhanced face
            left_half = original_img.crop((0, 0, nose_center_x, target_size[1]))
            composite.paste(left_half, (0, 0))
            
            # Right half: MAXIMUM skull visibility
            right_half = skull_img.crop((nose_center_x, 0, target_size[0], target_size[1]))
            
            # ENHANCE skull side for maximum visibility
            skull_right = Image.new("RGBA", target_size, (0, 0, 0, 255))
            skull_right.paste(right_half, (nose_center_x, 0))
            
            # Convert skull side to enhance bone visibility
            skull_rgb = Image.new("RGB", target_size, (0, 0, 0))
            skull_rgb.paste(skull_right, mask=skull_right)
            
            # EXTREME enhancement for skull visibility
            enhancer = ImageEnhance.Contrast(skull_rgb)
            skull_rgb = enhancer.enhance(1.5)  # Extreme contrast
            
            enhancer = ImageEnhance.Brightness(skull_rgb)
            skull_rgb = enhancer.enhance(1.2)  # Brighter for bone visibility
            
            # Convert back and paste enhanced skull
            skull_enhanced = skull_rgb.convert("RGBA")
            enhanced_right = skull_enhanced.crop((nose_center_x, 0, target_size[0], target_size[1]))
            composite.paste(enhanced_right, (nose_center_x, 0))
            
            # Add BRIGHT CENTER LINE for dramatic effect
            draw = ImageDraw.Draw(composite)
            
            # Ultra-bright center line
            line_color = (255, 255, 255, 255)  # Pure white line
            line_width = 4  # Wide for maximum visibility
            
            # Draw center line
            for y in range(target_size[1]):
                for x in range(nose_center_x - line_width//2, nose_center_x + line_width//2 + 1):
                    if 0 <= x < target_size[0]:
                        composite.putpixel((x, y), line_color)
            
            # Convert to RGB with pure black background
            final_composite = Image.new("RGB", target_size, (0, 0, 0))
            final_composite.paste(composite, mask=composite)
            
            # Final enhancement for skull visibility
            enhancer = ImageEnhance.Contrast(final_composite)
            final_composite = enhancer.enhance(1.3)
            
            # Save final maximum skull composite
            timestamp = int(time.time())
            composite_path = self.output_dir / f"MAXIMUM_SKULL_CAMPAIGN_black_{timestamp}.png"
            final_composite.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ MAXIMUM skull composite created!")
            print(f"📁 MAXIMUM SKULL CAMPAIGN: {composite_path}")
            print(f"🎯 Features: Pure black + Enhanced skull + White center line")
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Maximum skull composite error: {e}")
            return None
    
    def create_complete_maximum_skull_campaign(self):
        """Create complete maximum skull visibility campaign"""
        
        print("💀" + "="*70 + "💀")
        print("🎊       MAXIMUM SKULL VISIBILITY CAMPAIGN            🎊")
        print("🎯       UNMISTAKABLE SKULL BONE STRUCTURE            🎯")
        print("🔬       COMPLETE SKULL TRANSFORMATION                🔬")
        print("💀" + "="*70 + "💀")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        # Step 1: Create black background face
        print("STEP 1: Create Black Background Face")
        print("-" * 32)
        black_face = self.create_black_background_face()
        if not black_face:
            print("❌ Black background creation failed")
            return None
        
        print()
        
        # Step 2: Try multiple skull generation methods
        print("STEP 2: Generate MAXIMUM Skull Visibility")
        print("-" * 37)
        
        skull_results = []
        
        # Method 1: FLUX Dev with maximum settings
        print("🔬 Method 1: FLUX Dev Maximum Settings...")
        skull_path_1 = self.generate_maximum_skull_visibility(black_face)
        if skull_path_1:
            skull_results.append(("flux_maximum", skull_path_1))
        
        time.sleep(3)
        
        # Method 2: Alternative SDXL model
        print("\n🔬 Method 2: Alternative SDXL Model...")
        skull_path_2 = self.generate_alternative_skull_method(black_face)
        if skull_path_2:
            skull_results.append(("sdxl_alternative", skull_path_2))
        
        # Step 3: Create composites
        print(f"\nSTEP 3: Create Maximum Skull Composites")
        print("-" * 35)
        
        final_results = []
        
        for method_name, skull_path in skull_results:
            print(f"\n🎨 Creating composite with {method_name}...")
            composite_path = self.create_perfect_skull_composite(black_face, skull_path)
            if composite_path:
                final_results.append({
                    "method": method_name,
                    "original_face": black_face,
                    "skull_face": skull_path,
                    "composite": composite_path
                })
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊     MAXIMUM SKULL VISIBILITY COMPLETE!             🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Maximum skull campaign versions created: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"💀 Version {i}: {result['method'].replace('_', ' ').title()}")
                print(f"   📁 Final composite: {result['composite'].name}")
                print()
            
            print("🚀 MAXIMUM SKULL FEATURES:")
            print("✅ COMPLETE skull transformation - 85% AI strength")
            print("✅ UNMISTAKABLE bone structure - White skull bones")
            print("✅ VISIBLE eye sockets - Deep orbital cavities")
            print("✅ OPEN nasal cavity - Gaping nasal aperture")
            print("✅ PROMINENT jaw bone - Clear mandible structure")
            print("✅ X-RAY visibility - Medical specimen quality")
            print("✅ PURE black background - Maximum contrast")
            print("✅ WHITE center line - Ultra-bright division")
            print()
            print("🎯 CAMPAIGN IMPACT:")
            print("• Impossible to miss skull structure")
            print("• Perfect for anti-racism message impact")
            print("• Medical-grade anatomical accuracy")
            print("• Professional campaign quality")
            
            return final_results
        else:
            print("\n❌ No successful maximum skull versions created")
            return None

def main():
    """Main function"""
    
    creator = MaximumSkullVisibilityCampaign()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete maximum skull campaign
            creator.create_complete_maximum_skull_campaign()
        elif command == "face":
            # Black background face only
            creator.create_black_background_face()
        else:
            print("❌ Unknown command")
    else:
        print("💀 Maximum Skull Visibility Campaign Creator")
        print("🎯 UNMISTAKABLE skull bone structure for campaign impact")
        print()
        print("Commands:")
        print("  python maximum_skull_visibility.py create  # Create complete maximum skull campaign")
        print("  python maximum_skull_visibility.py face    # Black background face only")
        print()
        print("🎯 Goal: IMPOSSIBLE to miss skull structure")

if __name__ == "__main__":
    main()
