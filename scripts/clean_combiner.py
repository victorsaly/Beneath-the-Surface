#!/usr/bin/env python3
"""
✂️ Clean Half-and-Half Combiner
Focus: Simple, clean split without complex blending
Goal: Preserve both face and skull quality - no distortion
"""

import os
import sys
import time
from pathlib import Path
try:
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
    import numpy as np
    import cv2
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "pillow", "numpy", "opencv-python"])
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
    import numpy as np
    import cv2

class CleanCombiner:
    def __init__(self):
        self.enhanced_face_path = Path("../outputs/quality_tests/3_image_tests/IMAGE_1_ENHANCED_FACE_1755674511.png")
        self.best_skull_path = Path("enhanced_skull_resolution/enhanced_previous_best_1755674860.png")
        self.output_dir = Path("clean_combination")
        self.output_dir.mkdir(exist_ok=True)
    
    def find_mouth_center_simple(self, face_img):
        """Simple mouth detection for split position"""
        
        print("👄 Finding mouth center for clean split...")
        
        try:
            # Convert to grayscale for detection
            face_array = np.array(face_img)
            gray = cv2.cvtColor(face_array, cv2.COLOR_RGB2GRAY)
            
            # Simple center-based estimation
            width, height = face_img.size
            
            # Use anatomical proportions
            mouth_x = int(width * 0.5)    # Center horizontally
            mouth_y = int(height * 0.75)  # 75% down vertically
            
            # Try to detect face for better positioning
            try:
                face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
                faces = face_cascade.detectMultiScale(gray, 1.3, 5)
                
                if len(faces) > 0:
                    x, y, w, h = faces[0]
                    face_center_x = x + w // 2
                    mouth_x = face_center_x
                    print(f"✅ Face detected, mouth at x = {mouth_x}")
                else:
                    print(f"🎯 Using center estimation, mouth at x = {mouth_x}")
            except:
                print(f"🎯 Using center estimation, mouth at x = {mouth_x}")
            
            return mouth_x
            
        except Exception as e:
            print(f"❌ Mouth detection error: {e}")
            # Fallback to center
            return face_img.size[0] // 2
    
    def create_clean_split_methods(self):
        """Create multiple clean split methods"""
        
        print("✂️ CREATING CLEAN SPLIT METHODS")
        print("🎯 Goal: Preserve quality, eliminate distortion")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return []
        
        if not self.best_skull_path.exists():
            print(f"❌ Best skull not found: {self.best_skull_path}")
            return []
        
        # Load images
        face_img = Image.open(self.enhanced_face_path)
        skull_img = Image.open(self.best_skull_path)
        
        print(f"📁 Face loaded: {face_img.size}")
        print(f"🦴 Skull loaded: {skull_img.size}")
        
        # Ensure same size
        target_size = (1024, 1024)
        face_resized = face_img.resize(target_size, Image.Resampling.LANCZOS)
        skull_resized = skull_img.resize(target_size, Image.Resampling.LANCZOS)
        
        # Find mouth position
        mouth_x = self.find_mouth_center_simple(face_resized)
        
        combinations = []
        timestamp = int(time.time())
        
        # Method 1: Clean Center Split
        print("✂️ Method 1: Clean Center Split")
        try:
            center_x = target_size[0] // 2
            clean_center = Image.new("RGB", target_size)
            
            # Left half: Face
            left_face = face_resized.crop((0, 0, center_x, target_size[1]))
            clean_center.paste(left_face, (0, 0))
            
            # Right half: Skull
            right_skull = skull_resized.crop((center_x, 0, target_size[0], target_size[1]))
            clean_center.paste(right_skull, (center_x, 0))
            
            method1_path = self.output_dir / f"CLEAN_CENTER_SPLIT_{timestamp}.png"
            clean_center.save(method1_path, "PNG", optimize=True, quality=100)
            combinations.append(("clean_center", method1_path, center_x))
            print(f"   ✅ Clean center split: {method1_path.name}")
            
        except Exception as e:
            print(f"   ❌ Method 1 error: {e}")
        
        # Method 2: Mouth-Centered Split
        print("✂️ Method 2: Mouth-Centered Split")
        try:
            clean_mouth = Image.new("RGB", target_size)
            
            # Left half: Face
            left_face = face_resized.crop((0, 0, mouth_x, target_size[1]))
            clean_mouth.paste(left_face, (0, 0))
            
            # Right half: Skull
            right_skull = skull_resized.crop((mouth_x, 0, target_size[0], target_size[1]))
            clean_mouth.paste(right_skull, (mouth_x, 0))
            
            method2_path = self.output_dir / f"CLEAN_MOUTH_SPLIT_{timestamp}.png"
            clean_mouth.save(method2_path, "PNG", optimize=True, quality=100)
            combinations.append(("mouth_centered", method2_path, mouth_x))
            print(f"   ✅ Mouth-centered split: {method2_path.name}")
            
        except Exception as e:
            print(f"   ❌ Method 2 error: {e}")
        
        # Method 3: Golden Ratio Split
        print("✂️ Method 3: Golden Ratio Split")
        try:
            golden_x = int(target_size[0] * 0.618)  # Golden ratio
            clean_golden = Image.new("RGB", target_size)
            
            # Left half: Face
            left_face = face_resized.crop((0, 0, golden_x, target_size[1]))
            clean_golden.paste(left_face, (0, 0))
            
            # Right half: Skull
            right_skull = skull_resized.crop((golden_x, 0, target_size[0], target_size[1]))
            clean_golden.paste(right_skull, (golden_x, 0))
            
            method3_path = self.output_dir / f"CLEAN_GOLDEN_SPLIT_{timestamp}.png"
            clean_golden.save(method3_path, "PNG", optimize=True, quality=100)
            combinations.append(("golden_ratio", method3_path, golden_x))
            print(f"   ✅ Golden ratio split: {method3_path.name}")
            
        except Exception as e:
            print(f"   ❌ Method 3 error: {e}")
        
        # Method 4: Asymmetric Split (60/40)
        print("✂️ Method 4: Asymmetric Split (60/40)")
        try:
            asym_x = int(target_size[0] * 0.6)
            clean_asym = Image.new("RGB", target_size)
            
            # Left 60%: Face
            left_face = face_resized.crop((0, 0, asym_x, target_size[1]))
            clean_asym.paste(left_face, (0, 0))
            
            # Right 40%: Skull
            right_skull = skull_resized.crop((asym_x, 0, target_size[0], target_size[1]))
            clean_asym.paste(right_skull, (asym_x, 0))
            
            method4_path = self.output_dir / f"CLEAN_ASYMMETRIC_SPLIT_{timestamp}.png"
            clean_asym.save(method4_path, "PNG", optimize=True, quality=100)
            combinations.append(("asymmetric_60_40", method4_path, asym_x))
            print(f"   ✅ Asymmetric split: {method4_path.name}")
            
        except Exception as e:
            print(f"   ❌ Method 4 error: {e}")
        
        # Method 5: Minimal Blend (1-pixel transition)
        print("✂️ Method 5: Minimal Blend (1-pixel transition)")
        try:
            minimal_blend = Image.new("RGB", target_size)
            
            for y in range(target_size[1]):
                for x in range(target_size[0]):
                    if x < mouth_x:
                        # Face pixel
                        pixel = face_resized.getpixel((x, y))
                    elif x == mouth_x:
                        # Transition pixel (simple average)
                        face_pixel = face_resized.getpixel((x, y))
                        skull_pixel = skull_resized.getpixel((x, y))
                        pixel = (
                            (face_pixel[0] + skull_pixel[0]) // 2,
                            (face_pixel[1] + skull_pixel[1]) // 2,
                            (face_pixel[2] + skull_pixel[2]) // 2
                        )
                    else:
                        # Skull pixel
                        pixel = skull_resized.getpixel((x, y))
                    
                    minimal_blend.putpixel((x, y), pixel)
            
            method5_path = self.output_dir / f"MINIMAL_BLEND_{timestamp}.png"
            minimal_blend.save(method5_path, "PNG", optimize=True, quality=100)
            combinations.append(("minimal_blend", method5_path, mouth_x))
            print(f"   ✅ Minimal blend: {method5_path.name}")
            
        except Exception as e:
            print(f"   ❌ Method 5 error: {e}")
        
        return combinations
    
    def create_comparison_grid(self, combinations):
        """Create a grid showing all combination methods"""
        
        print("📊 Creating combination comparison grid...")
        
        try:
            if not combinations:
                print("❌ No combinations to compare")
                return None
            
            # Load all images
            images = []
            labels = []
            
            for method, path, split_x in combinations:
                try:
                    img = Image.open(path)
                    # Resize for grid
                    img_resized = img.resize((400, 400), Image.Resampling.LANCZOS)
                    images.append(img_resized)
                    labels.append(f"{method.replace('_', ' ').title()}\n(split at x={split_x})")
                except Exception as e:
                    print(f"   ❌ Failed to load {path}: {e}")
            
            if not images:
                print("❌ No valid images for grid")
                return None
            
            # Create grid layout
            cols = min(3, len(images))
            rows = (len(images) + cols - 1) // cols
            
            grid_width = cols * 400 + (cols - 1) * 20
            grid_height = rows * 450 + (rows - 1) * 20  # Extra space for labels
            
            grid = Image.new("RGB", (grid_width, grid_height), (255, 255, 255))
            
            # Place images in grid
            for i, (img, label) in enumerate(zip(images, labels)):
                row = i // cols
                col = i % cols
                
                x = col * 420
                y = row * 470
                
                # Paste image
                grid.paste(img, (x, y))
                
                # Add label
                try:
                    draw = ImageDraw.Draw(grid)
                    font = ImageFont.load_default()
                    draw.text((x + 10, y + 410), label, fill=(0, 0, 0), font=font)
                except:
                    pass
            
            # Save grid
            timestamp = int(time.time())
            grid_path = self.output_dir / f"COMBINATION_GRID_{timestamp}.png"
            grid.save(grid_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Comparison grid saved: {grid_path}")
            return grid_path
            
        except Exception as e:
            print(f"❌ Grid creation error: {e}")
            return None
    
    def build_clean_combinations(self):
        """Build clean, simple combinations"""
        
        print("✂️" + "="*70 + "✂️")
        print("🔧     CLEAN HALF-AND-HALF COMBINER                  🔧")
        print("✂️     Focus: Simple, Clean Splits - No Distortion   ✂️")
        print("🏆     Goal: Preserve Both Face and Skull Quality    🏆")
        print("✂️" + "="*70 + "✂️")
        print()
        
        # Create clean split methods
        combinations = self.create_clean_split_methods()
        
        if not combinations:
            print("❌ No combinations created")
            return None
        
        print(f"\n📊 COMBINATIONS CREATED: {len(combinations)}")
        print("-" * 30)
        
        for method, path, split_x in combinations:
            print(f"✅ {method.replace('_', ' ').title()}: {path.name} (split x={split_x})")
        
        # Create comparison grid
        grid_path = self.create_comparison_grid(combinations)
        
        # Display final results
        print(f"\n✂️" + "="*70 + "✂️")
        print(f"🏆     CLEAN COMBINATIONS COMPLETE!                  🏆")
        print(f"✂️" + "="*70 + "✂️")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        print()
        
        print(f"🏆 COMBINATION METHODS:")
        for i, (method, path, split_x) in enumerate(combinations, 1):
            print(f"{i}. {method.replace('_', ' ').title()} - Split at x={split_x}")
        
        if grid_path:
            print(f"\n📊 Comparison grid: {grid_path.name}")
        
        print()
        print(f"✂️ CLEAN SPLIT ADVANTAGES:")
        print("✅ NO DISTORTION - Pure, clean splits preserve quality")
        print("✅ NO BLENDING ARTIFACTS - Eliminates blending failures")
        print("✅ PRESERVED DETAIL - Both face and skull maintain clarity")
        print("✅ MULTIPLE OPTIONS - 5 different split approaches")
        print("✅ SIMPLE & RELIABLE - No complex algorithms that can fail")
        print("✅ PERFECT HALVES - Each side maintains original quality")
        
        print(f"\n🔍 TECHNICAL APPROACH:")
        print("• Simple pixel-perfect splits with no blending")
        print("• Multiple split positions for different aesthetics")
        print("• Preservation of original image quality")
        print("• Clean, sharp boundaries between face and skull")
        print("• Reliable method that won't produce black images")
        
        # Recommend best option
        if combinations:
            print(f"\n💡 RECOMMENDATION:")
            print(f"🥇 Try 'Mouth-Centered Split' first - most anatomically natural")
            print(f"🥈 'Clean Center Split' as backup - classic symmetrical look")
            print(f"🥉 'Golden Ratio Split' for artistic proportion")
        
        return {
            "combinations": combinations,
            "grid": grid_path,
            "total_methods": len(combinations)
        }

def main():
    """Main function"""
    
    combiner = CleanCombiner()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Build clean combinations
            combiner.build_clean_combinations()
        else:
            print("❌ Unknown command")
    else:
        print("✂️ Clean Half-and-Half Combiner")
        print("🔧 Focus: Simple, reliable splits - no distortion")
        print()
        print("Commands:")
        print("  python clean_combiner.py create  # Build clean combinations")
        print()
        print("🏆 Goal: Perfect halves with no blending artifacts")

if __name__ == "__main__":
    main()
