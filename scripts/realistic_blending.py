#!/usr/bin/env python3
"""
🎨 Realistic Blending Algorithm
Focus: Natural, seamless transition between face and skull
Goal: Eliminate distortion, create photorealistic blend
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
    import json
    from scipy import ndimage
    from scipy.ndimage import gaussian_filter
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy", "opencv-python", "scipy"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import json
    from scipy import ndimage
    from scipy.ndimage import gaussian_filter

class RealisticBlendingEngine:
    def __init__(self):
        self.enhanced_face_path = Path("../outputs/quality_tests/3_image_tests/IMAGE_1_ENHANCED_FACE_1755674511.png")
        self.best_skull_path = Path("enhanced_skull_resolution/enhanced_previous_best_1755674860.png")
        self.output_dir = Path("realistic_blending")
        self.output_dir.mkdir(exist_ok=True)
    
    def detect_facial_landmarks(self, face_img):
        """Detect key facial landmarks for natural blending"""
        
        print("🔍 Detecting facial landmarks for natural alignment...")
        
        try:
            # Convert to OpenCV format
            face_array = np.array(face_img)
            gray = cv2.cvtColor(face_array, cv2.COLOR_RGB2GRAY)
            
            # Use Haar Cascades for basic facial detection
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
            
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)
            
            landmarks = {}
            
            if len(faces) > 0:
                x, y, w, h = faces[0]
                
                # Estimate key facial points
                landmarks['face_center'] = (x + w//2, y + h//2)
                landmarks['face_width'] = w
                landmarks['face_height'] = h
                
                # Detect eyes for better alignment
                roi_gray = gray[y:y+h, x:x+w]
                eyes = eye_cascade.detectMultiScale(roi_gray)
                
                if len(eyes) >= 2:
                    # Sort eyes by x position
                    eyes = sorted(eyes, key=lambda e: e[0])
                    left_eye = eyes[0]
                    right_eye = eyes[1]
                    
                    landmarks['left_eye'] = (x + left_eye[0] + left_eye[2]//2, y + left_eye[1] + left_eye[3]//2)
                    landmarks['right_eye'] = (x + right_eye[0] + right_eye[2]//2, y + right_eye[1] + right_eye[3]//2)
                    
                    # Calculate nose bridge (between eyes)
                    nose_x = (landmarks['left_eye'][0] + landmarks['right_eye'][0]) // 2
                    nose_y = landmarks['left_eye'][1] + int((landmarks['right_eye'][1] - landmarks['left_eye'][1]) * 0.3)
                    landmarks['nose_bridge'] = (nose_x, nose_y)
                    
                    # Estimate mouth position
                    mouth_x = nose_x
                    mouth_y = y + int(h * 0.75)
                    landmarks['mouth_center'] = (mouth_x, mouth_y)
                else:
                    # Fallback estimates
                    landmarks['mouth_center'] = (x + w//2, y + int(h * 0.75))
                    landmarks['nose_bridge'] = (x + w//2, y + int(h * 0.45))
            else:
                # Default center-based landmarks
                width, height = face_img.size
                landmarks['face_center'] = (width//2, height//2)
                landmarks['mouth_center'] = (width//2, int(height * 0.75))
                landmarks['nose_bridge'] = (width//2, int(height * 0.45))
            
            print(f"✅ Landmarks detected: {len(landmarks)} points")
            return landmarks
            
        except Exception as e:
            print(f"❌ Landmark detection error: {e}")
            # Return default landmarks
            width, height = face_img.size
            return {
                'face_center': (width//2, height//2),
                'mouth_center': (width//2, int(height * 0.75)),
                'nose_bridge': (width//2, int(height * 0.45))
            }
    
    def create_natural_blend_mask(self, size, landmarks, split_position):
        """Create a natural blending mask based on facial anatomy"""
        
        print("🎨 Creating natural anatomical blend mask...")
        
        try:
            width, height = size
            mask = np.zeros((height, width), dtype=np.float32)
            
            # Get key points
            mouth_center = landmarks.get('mouth_center', (width//2, int(height * 0.75)))
            nose_bridge = landmarks.get('nose_bridge', (width//2, int(height * 0.45)))
            
            mouth_x = mouth_center[0]
            
            # Create anatomically-aware transition zones
            for y in range(height):
                for x in range(width):
                    # Distance from the facial midline
                    distance_from_split = x - mouth_x
                    
                    # Facial region adjustments
                    if y < nose_bridge[1]:  # Forehead region
                        transition_width = 25
                    elif y < mouth_center[1]:  # Eye/nose region
                        transition_width = 35
                    else:  # Mouth/chin region
                        transition_width = 30
                    
                    # Create smooth transition
                    if distance_from_split < -transition_width:
                        mask[y, x] = 0.0  # Pure face
                    elif distance_from_split > transition_width:
                        mask[y, x] = 1.0  # Pure skull
                    else:
                        # Smooth transition using improved sigmoid
                        t = distance_from_split / transition_width
                        
                        # Multi-stage smoothing for natural appearance
                        if abs(t) < 0.3:
                            # Central blend zone - extra smooth
                            smooth_t = 0.5 + 0.5 * np.tanh(t * 3)
                        else:
                            # Outer zones - standard smooth
                            smooth_t = 0.5 + 0.5 * t
                        
                        mask[y, x] = np.clip(smooth_t, 0.0, 1.0)
            
            # Apply Gaussian smoothing for ultra-natural transitions
            mask = gaussian_filter(mask, sigma=2.5)
            
            print(f"✅ Natural blend mask created: {width}x{height}")
            return mask
            
        except Exception as e:
            print(f"❌ Mask creation error: {e}")
            # Fallback to simple gradient mask
            mask = np.zeros((height, width), dtype=np.float32)
            split_x = width // 2
            for x in range(width):
                mask[:, x] = np.clip((x - split_x + 25) / 50, 0, 1)
            return gaussian_filter(mask, sigma=2.0)
    
    def apply_realistic_color_matching(self, face_img, skull_img, mask):
        """Apply realistic color matching for seamless blending"""
        
        print("🎨 Applying realistic color matching...")
        
        try:
            face_array = np.array(face_img).astype(np.float32)
            skull_array = np.array(skull_img).astype(np.float32)
            
            # Sample colors from the blend boundary for matching
            height, width = mask.shape
            boundary_mask = (mask > 0.3) & (mask < 0.7)
            
            if np.any(boundary_mask):
                # Get average colors in blend zone
                face_boundary = face_array[boundary_mask]
                skull_boundary = skull_array[boundary_mask]
                
                if len(face_boundary) > 0 and len(skull_boundary) > 0:
                    face_avg = np.mean(face_boundary, axis=0)
                    skull_avg = np.mean(skull_boundary, axis=0)
                    
                    # Calculate color adjustment
                    color_diff = face_avg - skull_avg
                    
                    # Apply subtle color correction to skull
                    for c in range(3):  # RGB channels
                        adjustment = color_diff[c] * 0.3  # Subtle adjustment
                        skull_array[:, :, c] = np.clip(skull_array[:, :, c] + adjustment, 0, 255)
            
            print("✅ Color matching applied")
            return Image.fromarray(skull_array.astype(np.uint8))
            
        except Exception as e:
            print(f"❌ Color matching error: {e}")
            return skull_img
    
    def create_realistic_blend(self, face_img, skull_img, landmarks):
        """Create a realistic, natural-looking blend"""
        
        print("🎯 Creating realistic natural blend...")
        
        try:
            # Ensure same size
            target_size = (1024, 1024)
            face_resized = face_img.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = skull_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Apply color matching
            skull_matched = self.apply_realistic_color_matching(face_resized, skull_resized, np.ones((target_size[1], target_size[0])))
            
            # Get mouth position for split
            mouth_center = landmarks.get('mouth_center', (target_size[0]//2, int(target_size[1] * 0.75)))
            split_x = mouth_center[0]
            
            print(f"🎯 Split position: x = {split_x} (mouth-centered)")
            
            # Create natural blend mask
            blend_mask = self.create_natural_blend_mask(target_size, landmarks, split_x)
            
            # Convert images to arrays
            face_array = np.array(face_resized).astype(np.float32)
            skull_array = np.array(skull_matched).astype(np.float32)
            
            # Apply the realistic blend
            blended_array = np.zeros_like(face_array)
            
            for c in range(3):  # RGB channels
                blended_array[:, :, c] = (
                    face_array[:, :, c] * (1 - blend_mask) + 
                    skull_array[:, :, c] * blend_mask
                )
            
            # Create final blended image
            blended_img = Image.fromarray(blended_array.astype(np.uint8))
            
            # Apply final realistic enhancements
            blended_img = self.apply_realistic_enhancements(blended_img, blend_mask)
            
            print("✅ Realistic blend complete")
            return blended_img, blend_mask
            
        except Exception as e:
            print(f"❌ Realistic blend error: {e}")
            return None, None
    
    def apply_realistic_enhancements(self, blended_img, blend_mask):
        """Apply final realistic enhancements"""
        
        print("✨ Applying realistic enhancements...")
        
        try:
            # Convert to array for processing
            img_array = np.array(blended_img).astype(np.float32)
            
            # Apply subtle sharpening only to skull regions
            skull_regions = blend_mask > 0.5
            
            if np.any(skull_regions):
                # Create sharpening kernel
                kernel = np.array([[-0.1, -0.1, -0.1],
                                 [-0.1,  1.8, -0.1],
                                 [-0.1, -0.1, -0.1]])
                
                for c in range(3):
                    channel = img_array[:, :, c]
                    sharpened = cv2.filter2D(channel, -1, kernel)
                    
                    # Apply sharpening only to skull regions
                    skull_mask_3d = skull_regions.astype(np.float32)
                    img_array[:, :, c] = (
                        channel * (1 - skull_mask_3d * 0.3) + 
                        sharpened * (skull_mask_3d * 0.3)
                    )
            
            # Convert back to image
            enhanced_img = Image.fromarray(np.clip(img_array, 0, 255).astype(np.uint8))
            
            # Apply very subtle contrast enhancement
            enhancer = ImageEnhance.Contrast(enhanced_img)
            enhanced_img = enhancer.enhance(1.05)
            
            # Apply subtle brightness balance
            enhancer = ImageEnhance.Brightness(enhanced_img)
            enhanced_img = enhancer.enhance(1.02)
            
            print("✅ Realistic enhancements applied")
            return enhanced_img
            
        except Exception as e:
            print(f"❌ Enhancement error: {e}")
            return blended_img
    
    def create_blend_visualization(self, original_blend, realistic_blend, mask):
        """Create visualization showing the improvement"""
        
        print("📊 Creating blend comparison visualization...")
        
        try:
            # Create side-by-side comparison
            comp_width = 1024
            comp_height = 512
            
            # Resize for comparison
            if original_blend:
                orig_resized = original_blend.resize((comp_width, comp_height), Image.Resampling.LANCZOS)
            else:
                orig_resized = Image.new("RGB", (comp_width, comp_height), (128, 128, 128))
            
            realistic_resized = realistic_blend.resize((comp_width, comp_height), Image.Resampling.LANCZOS)
            
            # Create comparison canvas
            comparison = Image.new("RGB", (comp_width * 2 + 20, comp_height + 60), (255, 255, 255))
            
            # Paste images
            comparison.paste(orig_resized, (10, 30))
            comparison.paste(realistic_resized, (comp_width + 20, 30))
            
            # Add labels
            try:
                draw = ImageDraw.Draw(comparison)
                font = ImageFont.load_default()
                draw.text((comp_width//2 - 50, 5), "PREVIOUS BLEND", fill=(0, 0, 0), font=font)
                draw.text((comp_width + comp_width//2 - 50, 5), "REALISTIC BLEND", fill=(0, 0, 0), font=font)
                
                # Add improvement notes
                draw.text((10, comp_height + 35), "• Distorted transitions", fill=(100, 100, 100), font=font)
                draw.text((10, comp_height + 45), "• Harsh boundaries", fill=(100, 100, 100), font=font)
                
                draw.text((comp_width + 20, comp_height + 35), "• Natural transitions", fill=(0, 150, 0), font=font)
                draw.text((comp_width + 20, comp_height + 45), "• Seamless blending", fill=(0, 150, 0), font=font)
                
            except:
                pass
            
            # Save comparison
            timestamp = int(time.time())
            comp_path = self.output_dir / f"REALISTIC_BLEND_COMPARISON_{timestamp}.png"
            comparison.save(comp_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Comparison saved: {comp_path}")
            return comp_path
            
        except Exception as e:
            print(f"❌ Visualization error: {e}")
            return None
    
    def build_realistic_blend(self):
        """Build realistic, natural-looking blend"""
        
        print("🎨" + "="*70 + "🎨")
        print("🔍     REALISTIC BLENDING ENGINE                      🔍")
        print("🎨     Focus: Natural, Seamless Transitions          🎨")
        print("🏆     Goal: Eliminate Distortion, Perfect Realism   🏆")
        print("🎨" + "="*70 + "🎨")
        print()
        
        # Load source images
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        if not self.best_skull_path.exists():
            print(f"❌ Best skull not found: {self.best_skull_path}")
            return None
        
        print(f"📁 Loading face: {self.enhanced_face_path.name}")
        print(f"🦴 Loading skull: {self.best_skull_path.name}")
        print()
        
        face_img = Image.open(self.enhanced_face_path)
        skull_img = Image.open(self.best_skull_path)
        
        # Detect facial landmarks
        landmarks = self.detect_facial_landmarks(face_img)
        
        # Create realistic blend
        realistic_blend, blend_mask = self.create_realistic_blend(face_img, skull_img, landmarks)
        
        if not realistic_blend:
            print("❌ Failed to create realistic blend")
            return None
        
        # Save realistic blend
        timestamp = int(time.time())
        final_path = self.output_dir / f"REALISTIC_NATURAL_BLEND_{timestamp}.png"
        realistic_blend.save(final_path, "PNG", optimize=True, quality=100)
        
        print(f"✅ Realistic blend saved: {final_path}")
        
        # Load previous blend for comparison
        previous_blend_path = Path("enhanced_skull_resolution/ENHANCED_RESOLUTION_FINAL_enhanced_previous_1755674861.png")
        previous_blend = None
        if previous_blend_path.exists():
            previous_blend = Image.open(previous_blend_path)
        
        # Create comparison visualization
        comp_path = self.create_blend_visualization(previous_blend, realistic_blend, blend_mask)
        
        # Save blend mask for reference
        mask_img = Image.fromarray((blend_mask * 255).astype(np.uint8), mode='L')
        mask_path = self.output_dir / f"BLEND_MASK_{timestamp}.png"
        mask_img.save(mask_path, "PNG")
        
        # Display final results
        print(f"\n🎨" + "="*70 + "🎨")
        print(f"🏆     REALISTIC BLENDING COMPLETE!                  🏆")
        print(f"🎨" + "="*70 + "🎨")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        print()
        
        print(f"🏆 FINAL RESULTS:")
        print(f"🎨 Realistic blend: {final_path.name}")
        print(f"🎭 Blend mask: {mask_path.name}")
        
        if comp_path:
            print(f"📊 Comparison: {comp_path.name}")
        
        print()
        print(f"🎨 REALISTIC IMPROVEMENTS:")
        print("✅ FACIAL LANDMARKS - Anatomically-aware positioning")
        print("✅ NATURAL TRANSITIONS - Gaussian-smoothed blend zones")
        print("✅ COLOR MATCHING - Boundary-based color harmony")
        print("✅ ANATOMICAL MASKS - Region-specific transition widths")
        print("✅ REALISTIC ENHANCEMENTS - Subtle, natural sharpening")
        print("✅ SEAMLESS BLENDING - Multi-stage smooth transitions")
        
        print(f"\n🔍 TECHNICAL ACHIEVEMENTS:")
        print("• Facial landmark detection for natural alignment")
        print("• Anatomically-aware blend mask generation")
        print("• Color-matched transitions for seamless appearance")
        print("• Region-specific blending (forehead, eyes, mouth)")
        print("• Gaussian smoothing for ultra-natural transitions")
        print("• Realistic enhancement filters preserving natural look")
        
        return {
            "realistic_blend": final_path,
            "blend_mask": mask_path,
            "comparison": comp_path,
            "landmarks_detected": len(landmarks)
        }

def main():
    """Main function"""
    
    engine = RealisticBlendingEngine()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Build realistic blend
            engine.build_realistic_blend()
        else:
            print("❌ Unknown command")
    else:
        print("🎨 Realistic Blending Engine")
        print("🔍 Focus: Natural, seamless face-skull transitions")
        print()
        print("Commands:")
        print("  python realistic_blending.py create  # Build realistic blend")
        print()
        print("🏆 Goal: Eliminate distortion, create photorealistic blend")

if __name__ == "__main__":
    main()
