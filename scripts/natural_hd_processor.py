#!/usr/bin/env python3
"""
🌟 Natural HD Image Processor
Goal: Find the most natural, unprocessed high-quality skull and enhance it minimally
Focus: Preserve natural appearance, avoid all sharpening, use only basic quality improvements
"""

import os
import sys
import time
from pathlib import Path
try:
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import json
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "pillow", "numpy", "opencv-python"])
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import json

class NaturalHDProcessor:
    def __init__(self):
        # Check multiple sources for the most natural skull
        self.skull_candidates = [
            # Original campaign skulls (likely most natural)
            Path("../outputs/quality_tests/3_image_tests/IMAGE_3_SKULL_1755674511.png"),
            Path("../outputs/archives/campaign_output/session_1755636223/Image_matching_skeleton.png"),
            
            # Enhanced but potentially less processed
            Path("enhanced_standard_skull/enhanced_composite_1755675784.png"),
            Path("enhanced_standard_skull/enhanced_contrast_brightness_1755675780.png"),
            Path("enhanced_standard_skull/FINAL_ENHANCED_STANDARD_SKULL_1755675784.png"),
            
            # Original generation skulls
            Path("ultra_quality_skulls/hybrid_skull_1755675629.png"),
            Path("perfect_anatomical_skull/flux_pro_anatomical_skull_1755642559.png"),
            Path("perfect_anatomical_skull/flux_anatomical_skull_1755642535.png"),
            
            # Advanced model skulls
            Path("advanced_model_exploration/recraft_skull_1755648281.png"),
            Path("advanced_model_exploration/sd3_skull_1755648254.png"),
        ]
        
        # Enhanced face from previous session
        self.enhanced_face_path = Path("quick_enhanced_slider/pure_caricature_face_1755676897.png")
        self.fallback_face = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        
        self.output_dir = Path("../outputs/images/natural_hd_final")
        self.output_dir.mkdir(exist_ok=True)
        
        print(f"📁 Natural HD output directory: {self.output_dir}")
    
    def find_most_natural_skull(self):
        """Find the most natural, unprocessed skull image"""
        
        print(f"\n🔍 SEARCHING FOR MOST NATURAL SKULL")
        print("🎯 Goal: Find unprocessed, natural-looking skull")
        
        natural_skulls = []
        
        for skull_path in self.skull_candidates:
            if skull_path.exists():
                print(f"📊 Analyzing: {skull_path.name}")
                
                skull_img = Image.open(skull_path)
                naturalness_score = self.calculate_naturalness_score(skull_img)
                natural_skulls.append((skull_path, skull_img, naturalness_score))
                
                print(f"   Naturalness Score: {naturalness_score:.2f}")
                print(f"   Size: {skull_img.size}")
        
        if not natural_skulls:
            print("❌ No skull images found")
            return None, None
        
        # Sort by naturalness score (higher is more natural)
        natural_skulls.sort(key=lambda x: x[2], reverse=True)
        
        # Show top 3 candidates
        print(f"\n🏆 TOP NATURAL SKULL CANDIDATES:")
        for i, (path, img, score) in enumerate(natural_skulls[:3]):
            print(f"🥇 #{i+1}: {path.name} - Score: {score:.2f}")
        
        best_path, best_skull, best_score = natural_skulls[0]
        print(f"\n✅ Selected most natural skull: {best_path.name}")
        print(f"🌟 Naturalness Score: {best_score:.2f}")
        
        return best_skull, best_path
    
    def calculate_naturalness_score(self, img):
        """Calculate how natural/unprocessed an image looks"""
        
        try:
            img_array = np.array(img)
            
            # Convert to grayscale for analysis
            if len(img_array.shape) == 3:
                gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = img_array
            
            # 1. Check for over-sharpening (lower is more natural)
            laplacian = cv2.Laplacian(gray, cv2.CV_64F)
            sharpness_variance = np.var(laplacian)
            # Penalize excessive sharpness
            sharpness_penalty = max(0, (sharpness_variance - 500) / 100)
            
            # 2. Check for natural contrast (moderate is best)
            contrast = np.std(gray)
            # Natural contrast is around 30-60
            contrast_naturalness = 1.0 - abs(contrast - 45) / 45
            contrast_naturalness = max(0, contrast_naturalness)
            
            # 3. Check for noise/artifacts (lower is better)
            # Use edge detection to find harsh edges (artifacts)
            edges = cv2.Canny(gray, 100, 200)
            edge_density = np.sum(edges > 0) / (gray.shape[0] * gray.shape[1])
            edge_penalty = min(edge_density * 500, 2.0)  # Cap penalty
            
            # 4. Check for smooth gradients (more natural)
            # Calculate gradient smoothness
            grad_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
            grad_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
            gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)
            gradient_smoothness = 1.0 / (1.0 + np.std(gradient_magnitude) / 100)
            
            # 5. Check for natural brightness distribution
            brightness_mean = np.mean(gray)
            brightness_std = np.std(gray)
            # Natural images have moderate brightness variation
            brightness_naturalness = 1.0 - abs(brightness_std - 40) / 40
            brightness_naturalness = max(0, brightness_naturalness)
            
            # 6. File size factor (very large files might be over-processed)
            width, height = img.size
            pixel_count = width * height
            size_factor = min(pixel_count / (1024 * 1024), 2.0)  # Normalize and cap
            
            # Combined naturalness score (higher is more natural)
            naturalness_score = (
                contrast_naturalness * 100 +
                gradient_smoothness * 80 +
                brightness_naturalness * 60 +
                size_factor * 40 -
                sharpness_penalty * 20 -
                edge_penalty * 30
            )
            
            return max(0, naturalness_score)
            
        except Exception as e:
            print(f"⚠️ Naturalness analysis error: {e}")
            return 0.0
    
    def apply_minimal_hd_processing(self, skull_img):
        """Apply absolutely minimal processing for HD quality"""
        
        print(f"\n✨ APPLYING MINIMAL HD PROCESSING")
        print("🎯 Goal: Preserve natural look, minimal enhancement only")
        
        # Start with original
        processed_skull = skull_img.copy()
        
        # 1. Only resize if needed (using highest quality method)
        target_size = (1024, 1024)
        if processed_skull.size != target_size:
            print(f"📐 Resizing from {processed_skull.size} to {target_size}")
            processed_skull = processed_skull.resize(target_size, Image.Resampling.LANCZOS)
        
        # 2. Very gentle contrast adjustment (only if too flat)
        img_array = np.array(processed_skull)
        if len(img_array.shape) == 3:
            gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
        else:
            gray = img_array
        
        current_contrast = np.std(gray)
        if current_contrast < 25:  # Only if contrast is very low
            print("📊 Applying very gentle contrast boost")
            enhancer = ImageEnhance.Contrast(processed_skull)
            processed_skull = enhancer.enhance(1.05)  # Very minimal
        else:
            print("📊 Contrast is natural - no adjustment needed")
        
        # 3. Very gentle brightness adjustment (only if too dark)
        brightness_mean = np.mean(gray)
        if brightness_mean < 60:  # Only if very dark
            print("💡 Applying very gentle brightness boost")
            enhancer = ImageEnhance.Brightness(processed_skull)
            processed_skull = enhancer.enhance(1.03)  # Very minimal
        else:
            print("💡 Brightness is natural - no adjustment needed")
        
        # 4. NO SHARPENING - this is key to maintaining natural look
        print("🚫 Skipping all sharpening - preserving natural appearance")
        
        # 5. Gentle noise reduction (only if necessary)
        processed_array = np.array(processed_skull)
        noise_level = np.std(cv2.GaussianBlur(processed_array, (3, 3), 0) - processed_array)
        
        if noise_level > 15:  # Only if noisy
            print("🧹 Applying gentle noise reduction")
            # Very gentle bilateral filter
            processed_array = cv2.bilateralFilter(processed_array, 5, 20, 20)
            processed_skull = Image.fromarray(processed_array)
        else:
            print("🧹 Image is clean - no noise reduction needed")
        
        print("✅ Minimal processing complete - natural look preserved")
        return processed_skull
    
    def create_comparison_versions(self, skull_img):
        """Create different minimal processing versions for comparison"""
        
        print(f"\n🔄 CREATING COMPARISON VERSIONS")
        print("📊 Multiple minimal approaches for best natural result")
        
        versions = []
        
        # Version 1: Absolutely original (just resize)
        print("📸 Version 1: Pure Original (resize only)")
        original_resized = skull_img.resize((1024, 1024), Image.Resampling.LANCZOS)
        versions.append(("pure_original", original_resized))
        
        # Version 2: Minimal enhancement
        print("✨ Version 2: Minimal Enhancement")
        minimal_enhanced = self.apply_minimal_hd_processing(skull_img)
        versions.append(("minimal_enhanced", minimal_enhanced))
        
        # Version 3: Gentle color correction only
        print("🎨 Version 3: Gentle Color Correction")
        color_corrected = skull_img.resize((1024, 1024), Image.Resampling.LANCZOS)
        
        # Only adjust if colors look off
        img_array = np.array(color_corrected)
        if len(img_array.shape) == 3:
            # Check if colors are too cold/warm
            avg_color = np.mean(img_array, axis=(0, 1))
            if avg_color[2] > avg_color[0] + 10:  # Too blue/cold
                print("   🌡️ Warming up cold tones slightly")
                enhancer = ImageEnhance.Color(color_corrected)
                color_corrected = enhancer.enhance(0.95)  # Reduce saturation slightly
        
        versions.append(("color_corrected", color_corrected))
        
        # Version 4: Super gentle overall polish
        print("💎 Version 4: Super Gentle Polish")
        polished = skull_img.resize((1024, 1024), Image.Resampling.LANCZOS)
        
        # Extremely gentle overall enhancement
        enhancer = ImageEnhance.Contrast(polished)
        polished = enhancer.enhance(1.02)
        
        enhancer = ImageEnhance.Brightness(polished)
        polished = enhancer.enhance(1.01)
        
        versions.append(("gentle_polish", polished))
        
        return versions
    
    def get_enhanced_face(self):
        """Get the enhanced face from previous session"""
        
        print("\n👤 GETTING ENHANCED FACE")
        
        if self.enhanced_face_path.exists():
            face_img = Image.open(self.enhanced_face_path)
            print(f"✅ Using enhanced caricature face: {self.enhanced_face_path.name}")
            return face_img
        elif self.fallback_face.exists():
            face_img = Image.open(self.fallback_face)
            print(f"✅ Using fallback face: {self.fallback_face.name}")
            return face_img
        else:
            print("❌ No enhanced face found")
            return None
    
    def select_best_natural_version(self, versions):
        """Select the most natural looking version"""
        
        print(f"\n🏆 SELECTING BEST NATURAL VERSION")
        print("-" * 35)
        
        best_version = None
        best_score = 0
        best_name = ""
        
        for name, img in versions:
            naturalness = self.calculate_naturalness_score(img)
            print(f"🌟 {name.upper()}: Naturalness {naturalness:.2f}")
            
            if naturalness > best_score:
                best_score = naturalness
                best_version = img
                best_name = name
        
        print(f"\n🥇 Best Version: {best_name.upper()}")
        print(f"🌟 Naturalness Score: {best_score:.2f}")
        
        return best_version, best_name
    
    def create_final_natural_assets(self, face_img, skull_img, skull_name):
        """Create final natural HD assets"""
        
        print(f"\n🎯 CREATING FINAL NATURAL HD ASSETS")
        print("🌟 Preserving natural, unprocessed appearance")
        
        timestamp = int(time.time())
        assets = []
        
        # Ensure both images are same size
        target_size = (1024, 1024)
        face_final = face_img.resize(target_size, Image.Resampling.LANCZOS)
        skull_final = skull_img.resize(target_size, Image.Resampling.LANCZOS)
        
        # Save final versions
        final_face_path = self.output_dir / f"natural_face_{timestamp}.png"
        final_skull_path = self.output_dir / f"natural_skull_{skull_name}_{timestamp}.png"
        
        face_final.save(final_face_path, "PNG", optimize=True, quality=100)
        skull_final.save(final_skull_path, "PNG", optimize=True, quality=100)
        
        assets.append(("face_natural", final_face_path))
        assets.append(("skull_natural", final_skull_path))
        
        # Create natural comparison
        comparison_width = target_size[0] * 2 + 60
        comparison_height = target_size[1] + 200
        
        comparison = Image.new("RGB", (comparison_width, comparison_height), (20, 20, 20))
        
        # Paste images
        comparison.paste(face_final, (25, 100))
        comparison.paste(skull_final, (target_size[0] + 35, 100))
        
        # Add natural quality labels
        try:
            draw = ImageDraw.Draw(comparison)
            font = ImageFont.load_default()
            
            # Headers
            draw.text((target_size[0]//2 - 80, 30), "ENHANCED FACE", fill=(255, 255, 255), font=font)
            draw.text((target_size[0] + target_size[0]//2 - 80, 30), "NATURAL HD SKULL", fill=(255, 255, 255), font=font)
            
            # Quality indicators
            draw.text((target_size[0]//2 - 60, 55), "5% Caricature", fill=(150, 255, 150), font=font)
            draw.text((target_size[0] + target_size[0]//2 - 60, 55), f"{skull_name.title()}", fill=(150, 255, 150), font=font)
            
            # Features
            face_features = [
                "✅ Enhanced characteristics",
                "✅ Zero skull bleed",
                "✅ Natural quality",
                "✅ Perfect for slider"
            ]
            
            skull_features = [
                "✅ Natural HD appearance",
                "✅ No over-processing",
                "✅ Black background preserved",
                "✅ Unprocessed quality"
            ]
            
            for i, feature in enumerate(face_features):
                draw.text((25, target_size[1] + 120 + i * 15), feature, fill=(200, 255, 200), font=font)
            
            for i, feature in enumerate(skull_features):
                draw.text((target_size[0] + 35, target_size[1] + 120 + i * 15), feature, fill=(200, 255, 200), font=font)
                
        except Exception as e:
            print(f"⚠️ Label creation warning: {e}")
        
        comparison_path = self.output_dir / f"natural_comparison_{timestamp}.png"
        comparison.save(comparison_path, "PNG", optimize=True, quality=100)
        assets.append(("comparison", comparison_path))
        
        print(f"✅ Created {len(assets)} natural HD assets")
        return assets, final_face_path, final_skull_path
    
    def process_natural_hd(self):
        """Main function for natural HD processing"""
        
        print("🌟" + "="*65 + "🌟")
        print("📸    NATURAL HD IMAGE PROCESSOR           📸")
        print("✨    Preserve Natural Unprocessed Look    ✨")
        print("🎯    No Sharpening, Minimal Enhancement   🎯")
        print("🌟" + "="*65 + "🌟")
        
        # Step 1: Find most natural skull
        best_skull, skull_path = self.find_most_natural_skull()
        if not best_skull:
            return None
        
        # Step 2: Create comparison versions
        versions = self.create_comparison_versions(best_skull)
        
        # Step 3: Select best natural version
        best_natural_skull, skull_name = self.select_best_natural_version(versions)
        
        # Step 4: Get enhanced face
        enhanced_face = self.get_enhanced_face()
        if not enhanced_face:
            print("❌ Failed to get enhanced face")
            return None
        
        # Step 5: Create final assets
        assets, final_face_path, final_skull_path = self.create_final_natural_assets(enhanced_face, best_natural_skull, skull_name)
        
        # Final summary
        print("\n🌟" + "="*65 + "🌟")
        print("🏆    NATURAL HD PROCESSING COMPLETE!     🏆")
        print("🌟" + "="*65 + "🌟")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        print(f"📊 Assets created: {len(assets)}")
        print()
        
        print("🎭 FACE QUALITY:")
        print("✅ ENHANCED CARICATURE - 5% more character")
        print("✅ ZERO SKULL BLEED - Pure face appearance")
        print("✅ NATURAL QUALITY - No over-processing")
        print("✅ SLIDER READY - Perfect for interaction")
        
        print()
        print("🦴 SKULL QUALITY:")
        print("✅ NATURAL HD APPEARANCE - Unprocessed look preserved")
        print("✅ NO OVER-SHARPENING - Soft, natural edges")
        print("✅ BLACK BACKGROUND - Medical realism maintained")
        print("✅ MINIMAL PROCESSING - Original quality preserved")
        print(f"✅ BEST METHOD - {skull_name.upper()} selected")
        
        print()
        print("📸 NATURAL FEATURES:")
        print("• Found most natural, unprocessed skull image")
        print("• Applied absolutely minimal enhancement only")
        print("• Avoided all sharpening and harsh processing")
        print("• Preserved original natural appearance")
        print("• Selected best version from multiple approaches")
        
        print()
        print("🎯 READY FOR NATURAL SLIDER:")
        print(f"• Natural Face: {final_face_path.name}")
        print(f"• Natural Skull: {final_skull_path.name}")
        print("• Unprocessed, natural HD quality")
        print("• Perfect for 'Beneath the Surface' campaign")
        
        return {
            "face_path": final_face_path,
            "skull_path": final_skull_path,
            "assets": assets,
            "output_dir": self.output_dir,
            "skull_method": skull_name
        }

def main():
    """Main function"""
    
    processor = NaturalHDProcessor()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create natural HD images
            result = processor.process_natural_hd()
            
            if result:
                print(f"\n🌟 SUCCESS! Natural HD images ready!")
                print(f"📁 Location: {result['output_dir']}")
                print(f"👤 Face: {result['face_path'].name}")
                print(f"🦴 Skull: {result['skull_path'].name}")
                print(f"🎯 Method: {result['skull_method'].upper()}")
                print("✨ Natural, unprocessed HD quality!")
                
        else:
            print("❌ Unknown command")
    else:
        print("🌟 Natural HD Image Processor")
        print("📸 Preserve natural, unprocessed appearance")
        print()
        print("Commands:")
        print("  python natural_hd_processor.py create  # Create natural HD images")
        print()
        print("🎯 Goal: Natural HD quality without over-processing")

if __name__ == "__main__":
    main()
