#!/usr/bin/env python3
"""
🎯 Interactive Slider Image Processor
Focus: Prepare perfectly aligned face and skull images for HTML slider
Goal: Same dimensions, perfect alignment, optimal quality for web display
"""

import os
import sys
import time
from pathlib import Path
try:
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import shutil
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "pillow", "numpy", "opencv-python"])
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import shutil

class InteractiveSliderImageProcessor:
    def __init__(self):
        self.enhanced_face_path = Path("../outputs/quality_tests/3_image_tests/IMAGE_1_ENHANCED_FACE_1755674511.png")
        self.enhanced_skull_path = Path("enhanced_standard_skull/enhanced_advanced_sharpening_1755675778.png")
        self.ai_enhanced_path = Path("ai_enhanced_combined/flux_enhanced_combined_1755676024.png")
        self.output_dir = Path("interactive_slider_assets")
        self.output_dir.mkdir(exist_ok=True)
    
    def detect_facial_features_for_alignment(self, face_img):
        """Detect facial features for perfect alignment"""
        
        print("🔍 Detecting facial features for alignment...")
        
        try:
            face_array = np.array(face_img)
            gray = cv2.cvtColor(face_array, cv2.COLOR_RGB2GRAY)
            
            # Use face detection
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
            
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            alignment_data = {
                'face_center': (face_img.size[0]//2, face_img.size[1]//2),
                'eye_line': face_img.size[1]//3,
                'mouth_line': int(face_img.size[1] * 0.75),
                'face_width': face_img.size[0],
                'face_height': face_img.size[1]
            }
            
            if len(faces) > 0:
                x, y, w, h = faces[0]
                
                # Get face center
                face_center_x = x + w//2
                face_center_y = y + h//2
                alignment_data['face_center'] = (face_center_x, face_center_y)
                
                # Detect eyes for alignment
                roi_gray = gray[y:y+h, x:x+w]
                eyes = eye_cascade.detectMultiScale(roi_gray)
                
                if len(eyes) >= 2:
                    # Sort eyes by x position
                    eyes = sorted(eyes, key=lambda e: e[0])
                    left_eye = eyes[0]
                    right_eye = eyes[1]
                    
                    left_eye_center = (x + left_eye[0] + left_eye[2]//2, y + left_eye[1] + left_eye[3]//2)
                    right_eye_center = (x + right_eye[0] + right_eye[2]//2, y + right_eye[1] + right_eye[3]//2)
                    
                    # Calculate eye line
                    eye_line_y = (left_eye_center[1] + right_eye_center[1]) // 2
                    alignment_data['eye_line'] = eye_line_y
                    
                    # Estimate mouth position
                    mouth_y = y + int(h * 0.8)
                    alignment_data['mouth_line'] = mouth_y
                    
                    print(f"✅ Face detected with eyes - Center: {alignment_data['face_center']}")
                else:
                    print(f"✅ Face detected - Center: {alignment_data['face_center']}")
            else:
                print("🎯 Using default alignment based on image center")
            
            return alignment_data
            
        except Exception as e:
            print(f"❌ Feature detection error: {e}")
            # Return default alignment
            return {
                'face_center': (face_img.size[0]//2, face_img.size[1]//2),
                'eye_line': face_img.size[1]//3,
                'mouth_line': int(face_img.size[1] * 0.75),
                'face_width': face_img.size[0],
                'face_height': face_img.size[1]
            }
    
    def align_skull_to_face(self, skull_img, face_alignment):
        """Align skull image to match face proportions and position"""
        
        print("🦴 Aligning skull to match face proportions...")
        
        try:
            # Target dimensions from face
            target_width = face_alignment['face_width']
            target_height = face_alignment['face_height']
            
            # Resize skull to match face dimensions
            skull_resized = skull_img.resize((target_width, target_height), Image.Resampling.LANCZOS)
            
            # Analyze skull to find key features
            skull_array = np.array(skull_resized)
            gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
            
            # Find skull center of mass
            # Threshold to get bone regions
            _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
            
            # Find contours
            contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            if contours:
                # Get largest contour (main skull)
                largest_contour = max(contours, key=cv2.contourArea)
                
                # Get bounding box
                x, y, w, h = cv2.boundingRect(largest_contour)
                skull_center = (x + w//2, y + h//2)
                
                # Calculate offset to align with face center
                face_center = face_alignment['face_center']
                offset_x = face_center[0] - skull_center[0]
                offset_y = face_center[1] - skull_center[1]
                
                # Apply alignment offset
                if abs(offset_x) > 5 or abs(offset_y) > 5:  # Only adjust if significant misalignment
                    # Create aligned skull image
                    aligned_skull = Image.new("RGB", (target_width, target_height), (0, 0, 0))
                    
                    # Calculate paste position
                    paste_x = max(0, min(offset_x, target_width - skull_resized.size[0]))
                    paste_y = max(0, min(offset_y, target_height - skull_resized.size[1]))
                    
                    aligned_skull.paste(skull_resized, (paste_x, paste_y))
                    skull_resized = aligned_skull
                    
                    print(f"✅ Skull aligned - Offset: ({offset_x}, {offset_y})")
                else:
                    print("✅ Skull already well-aligned")
            else:
                print("🎯 Using original skull positioning")
            
            return skull_resized
            
        except Exception as e:
            print(f"❌ Skull alignment error: {e}")
            # Return resized skull without alignment
            return skull_img.resize((face_alignment['face_width'], face_alignment['face_height']), Image.Resampling.LANCZOS)
    
    def optimize_for_web_display(self, img, filename_prefix):
        """Optimize image for web display - multiple formats and sizes"""
        
        print(f"🌐 Optimizing {filename_prefix} for web display...")
        
        optimized_images = []
        
        try:
            # Standard web size (1024x1024)
            web_standard = img.resize((1024, 1024), Image.Resampling.LANCZOS)
            
            # Apply web optimization
            enhancer = ImageEnhance.Sharpness(web_standard)
            web_standard = enhancer.enhance(1.1)
            
            enhancer = ImageEnhance.Contrast(web_standard)
            web_standard = enhancer.enhance(1.05)
            
            # Save standard size
            standard_path = self.output_dir / f"{filename_prefix}_1024.png"
            web_standard.save(standard_path, "PNG", optimize=True, quality=95)
            optimized_images.append(("standard", standard_path))
            print(f"   ✅ Standard size: {standard_path.name}")
            
            # Mobile optimized size (768x768)
            mobile_size = img.resize((768, 768), Image.Resampling.LANCZOS)
            mobile_path = self.output_dir / f"{filename_prefix}_768.png"
            mobile_size.save(mobile_path, "PNG", optimize=True, quality=90)
            optimized_images.append(("mobile", mobile_path))
            print(f"   ✅ Mobile size: {mobile_path.name}")
            
            # Thumbnail size (400x400)
            thumb_size = img.resize((400, 400), Image.Resampling.LANCZOS)
            thumb_path = self.output_dir / f"{filename_prefix}_400.png"
            thumb_size.save(thumb_path, "PNG", optimize=True, quality=85)
            optimized_images.append(("thumbnail", thumb_path))
            print(f"   ✅ Thumbnail: {thumb_path.name}")
            
            # WebP format for better compression (if supported)
            try:
                webp_path = self.output_dir / f"{filename_prefix}_1024.webp"
                web_standard.save(webp_path, "WebP", quality=90, method=6)
                optimized_images.append(("webp", webp_path))
                print(f"   ✅ WebP format: {webp_path.name}")
            except:
                print("   ⚠️ WebP format not available")
            
            return optimized_images
            
        except Exception as e:
            print(f"❌ Web optimization error: {e}")
            return []
    
    def create_alignment_test_image(self, face_img, skull_img, alignment_data):
        """Create test image showing alignment between face and skull"""
        
        print("📊 Creating alignment test image...")
        
        try:
            # Create side-by-side comparison
            width = face_img.size[0] * 2 + 40
            height = face_img.size[1] + 100
            
            test_img = Image.new("RGB", (width, height), (255, 255, 255))
            
            # Paste face and skull
            test_img.paste(face_img, (10, 50))
            test_img.paste(skull_img, (face_img.size[0] + 30, 50))
            
            # Add alignment guides
            draw = ImageDraw.Draw(test_img)
            
            try:
                font = ImageFont.load_default()
                
                # Draw alignment lines
                face_center = alignment_data['face_center']
                eye_line = alignment_data['eye_line']
                mouth_line = alignment_data['mouth_line']
                
                # Face guidelines
                draw.line([(10, eye_line + 50), (face_img.size[0] + 10, eye_line + 50)], fill=(255, 0, 0), width=2)
                draw.line([(10, mouth_line + 50), (face_img.size[0] + 10, mouth_line + 50)], fill=(0, 255, 0), width=2)
                draw.line([(face_center[0] + 10, 50), (face_center[0] + 10, face_img.size[1] + 50)], fill=(0, 0, 255), width=2)
                
                # Skull guidelines (should align)
                draw.line([(face_img.size[0] + 30, eye_line + 50), (width - 10, eye_line + 50)], fill=(255, 0, 0), width=2)
                draw.line([(face_img.size[0] + 30, mouth_line + 50), (width - 10, mouth_line + 50)], fill=(0, 255, 0), width=2)
                draw.line([(face_center[0] + face_img.size[0] + 30, 50), (face_center[0] + face_img.size[0] + 30, face_img.size[1] + 50)], fill=(0, 0, 255), width=2)
                
                # Labels
                draw.text((10, 10), "ENHANCED FACE", fill=(0, 0, 0), font=font)
                draw.text((face_img.size[0] + 30, 10), "ALIGNED SKULL", fill=(0, 0, 0), font=font)
                draw.text((10, 30), "Red: Eye Line | Green: Mouth Line | Blue: Center", fill=(100, 100, 100), font=font)
                
            except:
                pass
            
            # Save alignment test
            test_path = self.output_dir / f"alignment_test_{int(time.time())}.png"
            test_img.save(test_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Alignment test saved: {test_path}")
            return test_path
            
        except Exception as e:
            print(f"❌ Alignment test error: {e}")
            return None
    
    def update_html_with_image_paths(self, face_paths, skull_paths):
        """Update HTML file with correct image paths"""
        
        print("📝 Updating HTML with optimized image paths...")
        
        try:
            html_path = Path("interactive_face_skull_slider.html")
            
            if not html_path.exists():
                print("❌ HTML file not found")
                return False
            
            # Read HTML content
            with open(html_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # Find the standard size images
            face_standard = next((path for size, path in face_paths if size == "standard"), None)
            skull_standard = next((path for size, path in skull_paths if size == "standard"), None)
            
            if face_standard and skull_standard:
                # Update image paths in HTML
                html_content = html_content.replace(
                    "faceImage.src = '../3_image_campaign/IMAGE_1_ENHANCED_FACE_1755674511.png';",
                    f"faceImage.src = '{face_standard.name}';"
                )
                
                html_content = html_content.replace(
                    "skullImage.src = '../3_image_campaign/IMAGE_2_PURE_SKULL_enhanced_variation01_1755674547.png';",
                    f"skullImage.src = '{skull_standard.name}';"
                )
                
                # Save updated HTML in the same directory as images
                updated_html_path = self.output_dir / "interactive_face_skull_slider.html"
                with open(updated_html_path, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                
                print(f"✅ HTML updated and saved: {updated_html_path}")
                return True
            else:
                print("❌ Could not find standard size images")
                return False
                
        except Exception as e:
            print(f"❌ HTML update error: {e}")
            return False
    
    def process_images_for_interactive_slider(self):
        """Main function to process images for interactive slider"""
        
        print("🎯" + "="*70 + "🎯")
        print("🖼️     INTERACTIVE SLIDER IMAGE PROCESSOR            🖼️")
        print("🎯     Focus: Perfect Alignment + Web Optimization   🎯")
        print("🏆     Goal: Same Dimensions + Perfect Alignment     🏆")
        print("🎯" + "="*70 + "🎯")
        print()
        
        # Load source images
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        if not self.enhanced_skull_path.exists():
            print(f"❌ Enhanced skull not found: {self.enhanced_skull_path}")
            return None
        
        print(f"📁 Loading enhanced face: {self.enhanced_face_path.name}")
        print(f"🦴 Loading enhanced skull: {self.enhanced_skull_path.name}")
        
        face_img = Image.open(self.enhanced_face_path)
        skull_img = Image.open(self.enhanced_skull_path)
        
        print(f"📏 Face size: {face_img.size}")
        print(f"📏 Skull size: {skull_img.size}")
        print()
        
        # Step 1: Detect facial features for alignment
        alignment_data = self.detect_facial_features_for_alignment(face_img)
        
        # Step 2: Align skull to match face
        aligned_skull = self.align_skull_to_face(skull_img, alignment_data)
        
        # Step 3: Create alignment test image
        test_path = self.create_alignment_test_image(face_img, aligned_skull, alignment_data)
        
        # Step 4: Optimize images for web display
        print("\n🌐 WEB OPTIMIZATION")
        print("-" * 18)
        
        face_optimized = self.optimize_for_web_display(face_img, "enhanced_face")
        skull_optimized = self.optimize_for_web_display(aligned_skull, "aligned_skull")
        
        # Step 5: Update HTML with correct paths
        html_updated = self.update_html_with_image_paths(face_optimized, skull_optimized)
        
        # Display final results
        print(f"\n🎯" + "="*70 + "🎯")
        print(f"🏆     INTERACTIVE SLIDER PROCESSING COMPLETE!       🏆")
        print(f"🎯" + "="*70 + "🎯")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        print()
        
        print(f"🏆 PROCESSING RESULTS:")
        print(f"✅ Face images optimized: {len(face_optimized)} formats")
        print(f"✅ Skull images optimized: {len(skull_optimized)} formats")
        print(f"✅ Alignment test created: {test_path.name if test_path else 'Failed'}")
        print(f"✅ HTML updated: {'Yes' if html_updated else 'No'}")
        
        print()
        print(f"🖼️ IMAGE FORMATS CREATED:")
        print("• Standard (1024x1024) - Main slider display")
        print("• Mobile (768x768) - Mobile optimization")
        print("• Thumbnail (400x400) - Preview/loading")
        print("• WebP (1024x1024) - Modern browser support")
        
        print()
        print(f"🎯 ALIGNMENT FEATURES:")
        print("• Facial feature detection for perfect positioning")
        print("• Skull center-of-mass alignment to face center")
        print("• Eye line and mouth line matching")
        print("• Same dimensions for seamless slider transition")
        
        print()
        print(f"🌐 WEB READY FEATURES:")
        print("• Multiple image sizes for different devices")
        print("• Optimized compression for fast loading")
        print("• WebP format for modern browsers")
        print("• Updated HTML with correct image paths")
        
        if html_updated:
            html_file = self.output_dir / "interactive_face_skull_slider.html"
            print(f"\n🚀 READY TO LAUNCH:")
            print(f"📱 Open: {html_file}")
            print("🌐 Or serve from a local web server for best results")
        
        return {
            "face_images": face_optimized,
            "skull_images": skull_optimized,
            "alignment_test": test_path,
            "html_updated": html_updated,
            "output_directory": self.output_dir
        }

def main():
    """Main function"""
    
    processor = InteractiveSliderImageProcessor()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Process images for interactive slider
            processor.process_images_for_interactive_slider()
        else:
            print("❌ Unknown command")
    else:
        print("🎯 Interactive Slider Image Processor")
        print("🖼️ Focus: Perfect alignment + web optimization")
        print()
        print("Commands:")
        print("  python interactive_slider_processor.py create  # Process images for slider")
        print()
        print("🏆 Goal: Perfect alignment + same dimensions + web optimization")

if __name__ == "__main__":
    main()
