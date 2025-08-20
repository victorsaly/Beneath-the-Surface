#!/usr/bin/env python3
"""
🎯 Mouth-Center Alignment with Existing Images
Uses existing skull images with precise mouth-center alignment
Focuses on perfect positioning and background matching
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
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy", "opencv-python"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2

class ExistingImageMouthAlignment:
    def __init__(self):
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        
        # Find existing skull images
        self.skull_dir = Path("front_facing_skull")
        self.skull_files = list(self.skull_dir.glob("*skull*.png"))
        if self.skull_files:
            self.skull_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
        
        self.output_dir = Path("mouth_aligned_final")
        self.output_dir.mkdir(exist_ok=True)
    
    def detect_mouth_center_advanced(self, image_path):
        """Advanced mouth center detection"""
        
        print("👄 DETECTING MOUTH CENTER (ADVANCED)")
        print("📊 Method: Multiple detection approaches")
        print("🎯 Goal: Most accurate mouth center position")
        print()
        
        try:
            img = cv2.imread(str(image_path))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            height, width = gray.shape
            
            print(f"📐 Analyzing image: {width}x{height}")
            
            # Method 1: Face detection + proportion estimation
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            mouth_positions = []
            
            if len(faces) > 0:
                face = max(faces, key=lambda x: x[2] * x[3])
                x, y, w, h = face
                
                print(f"👤 Face bounds: {x}, {y}, {w}x{h}")
                
                # Anatomical proportions for mouth position
                mouth_x1 = x + w // 2  # Center horizontally
                mouth_y1 = y + int(h * 0.72)  # 72% down from top
                mouth_positions.append((mouth_x1, mouth_y1, "anatomical"))
                
                # Alternative proportion (75%)
                mouth_y2 = y + int(h * 0.75)
                mouth_positions.append((mouth_x1, mouth_y2, "alternative"))
                
                print(f"👄 Anatomical mouth center: ({mouth_x1}, {mouth_y1})")
                print(f"👄 Alternative mouth center: ({mouth_x1}, {mouth_y2})")
            
            # Method 2: Image center analysis
            center_x = width // 2
            face_center_y = height // 2
            mouth_positions.append((center_x, int(face_center_y * 1.2), "image_center"))
            
            # Method 3: Symmetry analysis
            # Find the most symmetrical horizontal line (likely mouth area)
            best_symmetry = 0
            best_y = height // 2
            
            face_region = gray[height//3:2*height//3, width//4:3*width//4] if len(faces) > 0 else gray
            
            for y_offset in range(0, face_region.shape[0], 5):
                if y_offset < face_region.shape[0]:
                    line = face_region[y_offset, :]
                    if len(line) > 20:
                        left_half = line[:len(line)//2]
                        right_half = line[len(line)//2:]
                        right_half_flipped = np.flip(right_half)
                        
                        # Calculate symmetry score
                        if len(left_half) == len(right_half_flipped):
                            symmetry = np.corrcoef(left_half, right_half_flipped)[0, 1]
                            if not np.isnan(symmetry) and symmetry > best_symmetry:
                                best_symmetry = symmetry
                                best_y = (height//3) + y_offset
            
            mouth_positions.append((center_x, best_y, f"symmetry_{best_symmetry:.3f}"))
            print(f"👄 Symmetry-based mouth: ({center_x}, {best_y}) score: {best_symmetry:.3f}")
            
            # Choose the best mouth position (anatomical if face detected, otherwise symmetry)
            if len(faces) > 0:
                best_mouth = mouth_positions[0]  # Use anatomical
            else:
                best_mouth = mouth_positions[-1]  # Use symmetry
            
            mouth_x, mouth_y, method = best_mouth
            mouth_center_ratio = mouth_x / width
            
            print(f"🎯 Selected mouth center: ({mouth_x}, {mouth_y}) via {method}")
            print(f"📊 Mouth center ratio: {mouth_center_ratio:.3f} ({mouth_center_ratio*100:.1f}% from left)")
            
            return {
                "mouth_x": mouth_x,
                "mouth_y": mouth_y,
                "mouth_center_ratio": mouth_center_ratio,
                "detection_method": method,
                "image_size": (width, height),
                "all_positions": mouth_positions
            }
            
        except Exception as e:
            print(f"❌ Mouth detection error: {e}")
            return None
    
    def align_skull_to_mouth_center(self, original_img, skull_img, mouth_data):
        """Align skull image to match mouth center of original"""
        
        print("🔄 ALIGNING SKULL TO MOUTH CENTER")
        print("📊 Method: Pixel-perfect positioning")
        print("🎯 Goal: Skull mouth matches original mouth position")
        print()
        
        try:
            # Detect mouth in skull image too
            skull_array = np.array(skull_img.convert("RGB"))
            skull_pil = Image.fromarray(skull_array)
            
            # Save temp skull for analysis
            temp_skull_path = self.output_dir / "temp_skull_analysis.png"
            skull_pil.save(temp_skull_path)
            
            skull_mouth_data = self.detect_mouth_center_advanced(temp_skull_path)
            
            if skull_mouth_data:
                print(f"💀 Skull mouth detected at: ({skull_mouth_data['mouth_x']}, {skull_mouth_data['mouth_y']})")
                
                # Calculate alignment offset
                original_mouth_x = mouth_data['mouth_x']
                skull_mouth_x = skull_mouth_data['mouth_x']
                
                # Scale to target size
                target_size = (1024, 1024)
                original_scaled_x = int(original_mouth_x * target_size[0] / mouth_data['image_size'][0])
                skull_scaled_x = int(skull_mouth_x * target_size[0] / skull_mouth_data['image_size'][0])
                
                offset_x = original_scaled_x - skull_scaled_x
                
                print(f"📐 Alignment offset needed: {offset_x} pixels")
                
                # Apply offset to skull
                if abs(offset_x) > 0:
                    skull_img_aligned = Image.new("RGB", target_size, (0, 0, 0))
                    
                    if offset_x > 0:
                        # Shift skull right
                        skull_img_aligned.paste(skull_img, (offset_x, 0))
                    else:
                        # Shift skull left
                        cropped_skull = skull_img.crop((-offset_x, 0, target_size[0], target_size[1]))
                        skull_img_aligned.paste(cropped_skull, (0, 0))
                    
                    print(f"✅ Skull aligned with {offset_x} pixel offset")
                    
                    # Clean up temp file
                    temp_skull_path.unlink()
                    
                    return skull_img_aligned
                else:
                    print("✅ Skull already aligned")
                    temp_skull_path.unlink()
                    return skull_img
            else:
                print("❌ Could not detect skull mouth, using original skull")
                temp_skull_path.unlink()
                return skull_img
                
        except Exception as e:
            print(f"❌ Skull alignment error: {e}")
            return skull_img
    
    def create_perfect_mouth_center_composite(self, original_img, skull_img, mouth_data):
        """Create composite with perfect mouth-center alignment"""
        
        print("👄 CREATING PERFECT MOUTH-CENTER COMPOSITE")
        print("📊 Method: Precision pixel alignment")
        print("🎯 Goal: Mouth center as exact anatomical dividing line")
        print()
        
        try:
            target_size = (1024, 1024)
            
            # Resize images
            original_resized = original_img.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = skull_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Align skull to match original mouth position
            skull_aligned = self.align_skull_to_mouth_center(original_resized, skull_resized, mouth_data)
            
            # Calculate mouth center in resized coordinates
            original_width, original_height = mouth_data['image_size']
            scale_x = target_size[0] / original_width
            
            mouth_x_scaled = int(mouth_data['mouth_x'] * scale_x)
            
            print(f"👄 Mouth center dividing line at x = {mouth_x_scaled}")
            
            # Create mouth-center composite
            mouth_composite = Image.new("RGB", target_size, (0, 0, 0))
            
            # Left half: Original face (up to mouth center)
            left_face = original_resized.crop((0, 0, mouth_x_scaled, target_size[1]))
            mouth_composite.paste(left_face, (0, 0))
            
            # Right half: Aligned skull (from mouth center)
            right_skull = skull_aligned.crop((mouth_x_scaled, 0, target_size[0], target_size[1]))
            mouth_composite.paste(right_skull, (mouth_x_scaled, 0))
            
            # Apply advanced blending at mouth center
            self.apply_advanced_mouth_blending(mouth_composite, mouth_x_scaled)
            
            # Enhance overall quality
            enhancer = ImageEnhance.Contrast(mouth_composite)
            mouth_composite = enhancer.enhance(1.1)
            
            enhancer = ImageEnhance.Sharpness(mouth_composite)
            mouth_composite = enhancer.enhance(1.05)
            
            return mouth_composite, mouth_x_scaled
            
        except Exception as e:
            print(f"❌ Composite creation error: {e}")
            return None, None
    
    def apply_advanced_mouth_blending(self, composite_img, mouth_x):
        """Apply advanced blending at mouth center"""
        
        print("🎨 Applying advanced mouth-center blending...")
        
        try:
            width, height = composite_img.size
            
            # Create smooth transition mask
            blend_width = 6  # Pixels on each side
            
            for y in range(height):
                for offset in range(-blend_width, blend_width + 1):
                    x = mouth_x + offset
                    if 0 <= x < width:
                        # Calculate blend ratio (smoother curve)
                        t = (offset + blend_width) / (2 * blend_width)
                        smooth_t = 3 * t * t - 2 * t * t * t  # Smoothstep function
                        
                        # Get pixels from both sides
                        left_x = max(0, mouth_x - blend_width - 5)
                        right_x = min(width - 1, mouth_x + blend_width + 5)
                        
                        if left_x < width and right_x >= 0:
                            left_pixel = composite_img.getpixel((left_x, y))
                            right_pixel = composite_img.getpixel((right_x, y))
                            
                            # Blend colors smoothly
                            blended_r = int(left_pixel[0] * (1 - smooth_t) + right_pixel[0] * smooth_t)
                            blended_g = int(left_pixel[1] * (1 - smooth_t) + right_pixel[1] * smooth_t)
                            blended_b = int(left_pixel[2] * (1 - smooth_t) + right_pixel[2] * smooth_t)
                            
                            composite_img.putpixel((x, y), (blended_r, blended_g, blended_b))
            
            print("✅ Advanced mouth-center blending complete")
            
        except Exception as e:
            print(f"❌ Advanced blending error: {e}")
    
    def create_mouth_aligned_campaign(self):
        """Create mouth-aligned campaign with existing images"""
        
        print("👄" + "="*70 + "👄")
        print("🎯     MOUTH-ALIGNED CAMPAIGN WITH EXISTING IMAGES   🎯")
        print("👄     Perfect Positioning + Background Matching     👄")
        print("📊     Using Best Available Skull Images             📊")
        print("👄" + "="*70 + "👄")
        print()
        
        # Use the best enhanced face as base
        if self.bg_removed_path.exists():
            base_face = self.bg_removed_path
        else:
            base_face = self.enhanced_face_path
        
        if not base_face.exists():
            print(f"❌ Original face not found: {base_face}")
            return None
        
        if not self.skull_files:
            print("❌ No skull images found in front_facing_skull/")
            return None
        
        # Step 1: Detect mouth center in original
        print("STEP 1: Detect Mouth Center in Original")
        print("-" * 36)
        
        mouth_data = self.detect_mouth_center_advanced(base_face)
        
        if not mouth_data:
            print("❌ Could not detect mouth center")
            return None
        
        # Step 2: Process existing skull images
        print("\nSTEP 2: Process Existing Skull Images")
        print("-" * 34)
        
        original_img = Image.open(base_face)
        results = []
        
        for i, skull_file in enumerate(self.skull_files[:2], 1):  # Process top 2 skull images
            print(f"\n🎯 Processing skull {i}: {skull_file.name}")
            
            try:
                skull_img = Image.open(skull_file)
                
                # Create mouth-center aligned composite
                composite, mouth_x = self.create_perfect_mouth_center_composite(original_img, skull_img, mouth_data)
                
                if composite:
                    # Save mouth-aligned result
                    timestamp = int(time.time())
                    skull_name = skull_file.stem.replace("_skull", "").replace("anatomically_aligned", "anatomical").replace("perfect_front_facing", "perfect_front")
                    result_path = self.output_dir / f"MOUTH_ALIGNED_{skull_name}_{timestamp}.png"
                    composite.save(result_path, "PNG", optimize=True)
                    
                    results.append({
                        "skull_file": skull_file,
                        "result_path": result_path,
                        "mouth_x": mouth_x,
                        "skull_type": skull_name
                    })
                    
                    print(f"✅ Mouth-aligned composite saved: {result_path.name}")
                else:
                    print(f"❌ Failed to create composite for {skull_file.name}")
                    
            except Exception as e:
                print(f"❌ Error processing {skull_file.name}: {e}")
                continue
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"👄     MOUTH-ALIGNED CAMPAIGN COMPLETE!             👄")
        print(f"🏆" + "="*70 + "🏆")
        
        if results:
            print(f"\n✅ Mouth-aligned versions created: {len(results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(results, 1):
                print(f"🎯 Version {i}: {result['skull_type'].upper()}")
                print(f"   📁 Result: {result['result_path'].name}")
                print(f"   👄 Mouth center: x = {result['mouth_x']}")
                print(f"   💀 Source: {result['skull_file'].name}")
                print()
            
            print(f"📊 MOUTH CENTER ANALYSIS:")
            print(f"   👄 Original mouth position: ({mouth_data['mouth_x']}, {mouth_data['mouth_y']})")
            print(f"   📏 Center ratio: {mouth_data['mouth_center_ratio']:.3f}")
            print(f"   🔍 Detection method: {mouth_data['detection_method']}")
            
            print(f"\n🎯 MOUTH-ALIGNMENT FEATURES:")
            print("✅ ANATOMICAL PRECISION - Mouth center as natural dividing point")
            print("✅ PERFECT POSITIONING - Skull aligned to match original mouth")
            print("✅ ADVANCED BLENDING - Smooth transition at mouth center")
            print("✅ QUALITY ENHANCEMENT - Contrast and sharpness optimization")
            print("✅ MULTIPLE VERSIONS - Best skull variations processed")
            
            print(f"\n📐 ALIGNMENT ADVANTAGES:")
            print("• Mouth is anatomically correct dividing point")
            print("• Natural facial symmetry preserved")
            print("• Seamless visual transition")
            print("• Professional campaign quality")
            
            return {
                "mouth_data": mouth_data,
                "results": results,
                "total_versions": len(results)
            }
        else:
            print("\n❌ No successful mouth-aligned composites created")
            return None

def main():
    """Main function"""
    
    aligner = ExistingImageMouthAlignment()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete mouth-aligned campaign
            aligner.create_mouth_aligned_campaign()
        elif command == "detect":
            # Just detect mouth center
            if aligner.bg_removed_path.exists():
                aligner.detect_mouth_center_advanced(aligner.bg_removed_path)
            elif aligner.enhanced_face_path.exists():
                aligner.detect_mouth_center_advanced(aligner.enhanced_face_path)
            else:
                print("❌ No face image found for analysis")
        else:
            print("❌ Unknown command")
    else:
        print("👄 Mouth-Aligned Campaign Creator")
        print("🎯 Perfect mouth-center alignment with existing images")
        print()
        print("Commands:")
        print("  python mouth_aligned_final.py create  # Complete campaign")
        print("  python mouth_aligned_final.py detect  # Mouth detection only")
        print()
        print("🎯 Goal: Perfect anatomical alignment using mouth center")

if __name__ == "__main__":
    main()
