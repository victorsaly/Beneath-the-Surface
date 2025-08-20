#!/usr/bin/env python3
"""
Enhanced Photo Compositor for "Beneath the Surface" Anti-Racism Campaign
Combines the reliability of OpenCV with advanced compositing techniques

Usage: python enhanced-photo-compositor.py <input_image> <skeleton_overlay>
"""

import sys
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
from rembg import remove
import json
from datetime import datetime
import argparse
import io

class EnhancedPhotoCompositor:
    def __init__(self, debug=False):
        """Initialize the enhanced photo compositor"""
        self.debug = debug
        
        # Initialize face detection cascades
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
        self.profile_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_profileface.xml')
        
        # Campaign configuration
        self.campaign_config = {
            "name": "Beneath the Surface",
            "message": "Different faces, same foundation",
            "call_to_action": "Take Part",
            "organization": "Stand Up To Racism",
            "website": "https://www.standuptoracism.org.uk/"
        }
        
        # Enhanced processing parameters
        self.params = {
            "split_position": 0.5,
            "blend_zone": 25,
            "skeleton_opacity": 0.85,
            "edge_softness": 6,
            "color_balance": 1.0,
            "contrast_enhancement": 1.1,
            "saturation_boost": 1.05,
            "sharpening": 1.2
        }
    
    def log(self, message):
        """Debug logging"""
        if self.debug:
            print(f"[DEBUG] {message}")
    
    def enhanced_face_detection(self, image_path):
        """Enhanced face detection with multiple methods"""
        try:
            img = cv2.imread(image_path)
            if img is None:
                raise ValueError(f"Could not load image: {image_path}")
            
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Try multiple detection methods
            faces = []
            
            # Method 1: Standard frontal face detection
            frontal_faces = self.face_cascade.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50)
            )
            faces.extend(frontal_faces)
            
            # Method 2: Profile face detection
            profile_faces = self.profile_cascade.detectMultiScale(
                gray, scaleFactor=1.1, minNeighbors=5, minSize=(50, 50)
            )
            faces.extend(profile_faces)
            
            # Method 3: Multi-scale detection for small faces
            small_faces = self.face_cascade.detectMultiScale(
                gray, scaleFactor=1.05, minNeighbors=3, minSize=(30, 30)
            )
            faces.extend(small_faces)
            
            self.log(f"Detected {len(faces)} face candidates")
            
            if len(faces) == 0:
                # Fallback: use center region
                h, w = img.shape[:2]
                face_region = {
                    'x': int(w // 4), 'y': int(h // 4), 'width': int(w // 2), 'height': int(h // 2),
                    'center_x': int(w // 2), 'center_y': int(h // 2), 'confidence': 0.0
                }
                self.log("No face detected, using center region")
            else:
                # Use the largest face
                largest_face = max(faces, key=lambda f: f[2] * f[3])
                x, y, w, h = largest_face
                
                # Enhanced face region with padding
                padding = 0.2  # 20% padding around detected face
                pad_x = int(w * padding)
                pad_y = int(h * padding)
                
                face_region = {
                    'x': int(max(0, x - pad_x)),
                    'y': int(max(0, y - pad_y)),
                    'width': int(min(img.shape[1], w + 2*pad_x)),
                    'height': int(min(img.shape[0], h + 2*pad_y)),
                    'center_x': int(x + w // 2),
                    'center_y': int(y + h // 2),
                    'confidence': len(faces) / 10.0  # Confidence based on detection count
                }
                
                self.log(f"Enhanced face region: {face_region}")
            
            # Detect eyes for additional validation
            eyes = self.eye_cascade.detectMultiScale(gray)
            eye_count = int(len(eyes))
            face_region['eyes_detected'] = eye_count
            
            self.log(f"Detected {eye_count} eyes")
            
            return img, face_region
            
        except Exception as e:
            print(f"Error in enhanced face detection: {e}")
            return None, None
    
    def professional_background_removal(self, image_path):
        """Professional background removal with edge refinement"""
        try:
            self.log("Performing professional background removal...")
            
            with open(image_path, 'rb') as input_file:
                input_data = input_file.read()
            
            # Remove background with AI
            output_data = remove(input_data)
            img_no_bg = Image.open(io.BytesIO(output_data))
            
            # Enhance alpha channel for better edges
            if img_no_bg.mode == 'RGBA':
                # Get alpha channel
                alpha = img_no_bg.split()[3]
                
                # Apply morphological operations to clean up edges
                alpha_np = np.array(alpha)
                kernel = np.ones((3,3), np.uint8)
                
                # Remove noise
                alpha_np = cv2.morphologyEx(alpha_np, cv2.MORPH_CLOSE, kernel)
                alpha_np = cv2.morphologyEx(alpha_np, cv2.MORPH_OPEN, kernel)
                
                # Smooth edges
                alpha_np = cv2.GaussianBlur(alpha_np, (3, 3), 0)
                
                # Create new alpha channel
                alpha_enhanced = Image.fromarray(alpha_np)
                
                # Combine with original RGB
                rgb = Image.merge('RGB', img_no_bg.split()[:3])
                img_no_bg = Image.merge('RGBA', rgb.split() + (alpha_enhanced,))
            
            self.log("Background removal completed with edge enhancement")
            return img_no_bg
            
        except Exception as e:
            print(f"Error in background removal: {e}")
            return None
    
    def prepare_premium_skeleton(self, skeleton_path, target_size):
        """Prepare skeleton with premium processing"""
        try:
            skeleton = Image.open(skeleton_path).convert('RGBA')
            skeleton = skeleton.resize(target_size, Image.Resampling.LANCZOS)
            
            # Enhance skeleton contrast and sharpness
            if skeleton.mode == 'RGBA':
                # Separate RGB and alpha
                rgb = Image.merge('RGB', skeleton.split()[:3])
                alpha = skeleton.split()[3]
                
                # Enhance contrast
                enhancer = ImageEnhance.Contrast(rgb)
                rgb = enhancer.enhance(self.params['contrast_enhancement'])
                
                # Enhance sharpness
                enhancer = ImageEnhance.Sharpness(rgb)
                rgb = enhancer.enhance(self.params['sharpening'])
                
                # Adjust alpha opacity
                alpha_enhancer = ImageEnhance.Brightness(alpha)
                alpha = alpha_enhancer.enhance(self.params['skeleton_opacity'])
                
                # Recombine
                skeleton = Image.merge('RGBA', rgb.split() + (alpha,))
            
            self.log(f"Premium skeleton prepared: {skeleton.size}")
            return skeleton
            
        except Exception as e:
            print(f"Error preparing skeleton: {e}")
            return None
    
    def create_professional_composite(self, face_img, skeleton_img, face_region):
        """Create professional-grade composite with advanced blending"""
        try:
            # Convert OpenCV to PIL if needed
            if isinstance(face_img, np.ndarray):
                face_img = cv2.cvtColor(face_img, cv2.COLOR_BGR2RGB)
                face_img = Image.fromarray(face_img)
            
            # Ensure consistent sizing
            target_size = face_img.size
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create high-quality composite
            composite = Image.new('RGBA', target_size, (0, 0, 0, 0))
            
            # Enhanced split calculation based on face detection
            if face_region and face_region['confidence'] > 0.5:
                # Use face-aware splitting
                face_center = face_region['center_x'] / target_size[0]
                split_x = int(target_size[0] * max(0.3, min(0.7, face_center)))
                self.log(f"Face-aware split at x={split_x}")
            else:
                # Standard split
                split_x = int(target_size[0] * self.params['split_position'])
                self.log(f"Standard split at x={split_x}")
            
            # Create sophisticated masks
            blend_zone = self.params['blend_zone']
            
            # Face mask with feathering
            mask_face = Image.new('L', target_size, 0)
            draw_face = ImageDraw.Draw(mask_face)
            
            # Create gradient blend zone
            for i in range(blend_zone * 2):
                opacity = int(255 * (1 - i / (blend_zone * 2)))
                x_pos = split_x - blend_zone + i
                if 0 <= x_pos < target_size[0]:
                    draw_face.line([(x_pos, 0), (x_pos, target_size[1])], fill=opacity)
            
            # Fill left side
            draw_face.rectangle([0, 0, split_x - blend_zone, target_size[1]], fill=255)
            
            # Skeleton mask (inverse)
            mask_skeleton = Image.new('L', target_size, 0)
            draw_skeleton = ImageDraw.Draw(mask_skeleton)
            
            # Create gradient blend zone
            for i in range(blend_zone * 2):
                opacity = int(255 * (i / (blend_zone * 2)))
                x_pos = split_x - blend_zone + i
                if 0 <= x_pos < target_size[0]:
                    draw_skeleton.line([(x_pos, 0), (x_pos, target_size[1])], fill=opacity)
            
            # Fill right side
            draw_skeleton.rectangle([split_x + blend_zone, 0, target_size[0], target_size[1]], fill=255)
            
            # Apply enhanced smoothing
            blur_radius = self.params['edge_softness']
            mask_face = mask_face.filter(ImageFilter.GaussianBlur(blur_radius))
            mask_skeleton = mask_skeleton.filter(ImageFilter.GaussianBlur(blur_radius))
            
            # Color enhancement on face
            if face_img.mode != 'RGBA':
                face_img = face_img.convert('RGBA')
            
            # Enhance face colors
            face_rgb = Image.merge('RGB', face_img.split()[:3])
            saturation_enhancer = ImageEnhance.Color(face_rgb)
            face_rgb = saturation_enhancer.enhance(self.params['saturation_boost'])
            face_img = Image.merge('RGBA', face_rgb.split() + (face_img.split()[3],))
            
            # Composite with masks
            composite = Image.composite(face_img, composite, mask_face)
            composite = Image.composite(skeleton_img, composite, mask_skeleton)
            
            self.log(f"Professional composite created: {composite.size}")
            return composite
            
        except Exception as e:
            print(f"Error creating professional composite: {e}")
            return None
    
    def add_premium_watermark(self, image, face_region):
        """Add premium campaign watermark with positioning"""
        try:
            watermark = Image.new('RGBA', image.size, (0, 0, 0, 0))
            draw = ImageDraw.Draw(watermark)
            
            width, height = image.size
            
            # Campaign text
            campaign_text = self.campaign_config['name']
            message_text = self.campaign_config['message']
            
            # Position based on face location
            if face_region and 'center_y' in face_region:
                # Position watermark to avoid face
                if face_region['center_y'] < height * 0.5:
                    # Face in upper half, put watermark at bottom
                    text_y = height - 60
                else:
                    # Face in lower half, put watermark at top
                    text_y = 20
            else:
                text_y = height - 60
            
            # Semi-transparent background
            bg_alpha = 80
            text_alpha = 150
            
            # Calculate text position
            try:
                # Try to use a nice font
                font_size = max(12, min(20, width // 40))
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
            except:
                font = ImageFont.load_default()
            
            # Get text dimensions
            bbox = draw.textbbox((0, 0), campaign_text, font=font)
            text_width = bbox[2] - bbox[0]
            
            text_x = width - text_width - 20
            
            # Draw background rectangle
            draw.rectangle([text_x - 10, text_y - 5, text_x + text_width + 10, text_y + 30], 
                          fill=(0, 0, 0, bg_alpha))
            
            # Draw text
            draw.text((text_x, text_y), campaign_text, fill=(255, 255, 255, text_alpha), font=font)
            
            # Small message text
            if font_size > 14:
                small_font_size = font_size - 4
                try:
                    small_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", small_font_size)
                except:
                    small_font = font
                
                draw.text((text_x, text_y + 18), message_text[:20] + "...", 
                         fill=(200, 200, 200, text_alpha - 50), font=small_font)
            
            return Image.alpha_composite(image, watermark)
            
        except Exception as e:
            self.log(f"Warning: Could not add premium watermark: {e}")
            return image
    
    def process_image(self, input_path, skeleton_path, output_path=None):
        """Enhanced processing pipeline"""
        try:
            print(f"🎭 Enhanced Processing for '{self.campaign_config['name']}' Campaign")
            print(f"📸 Input: {input_path}")
            print(f"💀 Skeleton: {skeleton_path}")
            
            if output_path is None:
                base_name = os.path.splitext(os.path.basename(input_path))[0]
                output_path = f"../outputs/quality_tests/test_images/output/{base_name}_enhanced_campaign.png"
            
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            print(f"💾 Output: {output_path}")
            
            # Step 1: Enhanced face detection
            print("\n🔍 Step 1: Enhanced face detection...")
            face_img, face_region = self.enhanced_face_detection(input_path)
            if face_img is None:
                print("❌ Failed to load image")
                return False
            
            confidence = face_region.get('confidence', 0) if face_region else 0
            eyes = face_region.get('eyes_detected', 0) if face_region else 0
            print(f"   Face confidence: {confidence:.2f}, Eyes detected: {eyes}")
            
            # Step 2: Professional background removal
            print("🎭 Step 2: Professional background removal...")
            face_no_bg = self.professional_background_removal(input_path)
            if face_no_bg:
                print("   ✅ Background removed with edge enhancement")
                # Use the background-removed version
                face_img = face_no_bg
            else:
                print("   ⚠️  Using original image (background removal failed)")
                if isinstance(face_img, np.ndarray):
                    face_img = cv2.cvtColor(face_img, cv2.COLOR_BGR2RGB)
                    face_img = Image.fromarray(face_img)
                if face_img.mode != 'RGBA':
                    face_img = face_img.convert('RGBA')
            
            # Step 3: Premium skeleton preparation
            print("💀 Step 3: Premium skeleton preparation...")
            target_size = face_img.size
            skeleton_img = self.prepare_premium_skeleton(skeleton_path, target_size)
            if skeleton_img is None:
                print("❌ Failed to prepare skeleton")
                return False
            
            # Step 4: Professional compositing
            print("🎨 Step 4: Professional compositing...")
            composite = self.create_professional_composite(face_img, skeleton_img, face_region)
            if composite is None:
                print("❌ Failed to create composite")
                return False
            
            # Step 5: Premium watermarking
            print("📝 Step 5: Premium watermarking...")
            final_image = self.add_premium_watermark(composite, face_region)
            
            # Step 6: Save with maximum quality
            print("💾 Step 6: Saving enhanced result...")
            final_image.save(output_path, 'PNG', quality=100, optimize=True)
            
            # Step 7: Enhanced metadata
            processing_stats = {
                "input_size": f"{face_img.size[0]}x{face_img.size[1]}",
                "output_size": f"{final_image.size[0]}x{final_image.size[1]}",
                "face_confidence": confidence,
                "eyes_detected": eyes,
                "background_removed": face_no_bg is not None,
                "enhancement_level": "professional"
            }
            
            metadata = {
                "campaign": self.campaign_config,
                "processing": {
                    "timestamp": datetime.now().isoformat(),
                    "input_file": os.path.basename(input_path),
                    "output_file": os.path.basename(output_path),
                    "face_region": face_region,
                    "parameters": self.params,
                    "stats": processing_stats,
                    "version": "enhanced_v1.0"
                }
            }
            
            metadata_path = output_path.replace('.png', '_enhanced_metadata.json')
            with open(metadata_path, 'w') as f:
                json.dump(metadata, f, indent=2)
            
            print(f"\n✅ Enhanced processing completed!")
            print(f"📄 Premium campaign image: {output_path}")
            print(f"📊 Enhanced metadata: {metadata_path}")
            print(f"🎯 Message: '{self.campaign_config['message']}'")
            print(f"💪 Quality: Professional-grade with face confidence {confidence:.2f}")
            
            return True
            
        except Exception as e:
            print(f"❌ Error in enhanced processing: {e}")
            if self.debug:
                import traceback
                traceback.print_exc()
            return False

def main():
    """Enhanced main entry point"""
    parser = argparse.ArgumentParser(
        description='Enhanced Photo Compositor for "Beneath the Surface" Campaign',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Enhanced Features:
  • Multi-method face detection with confidence scoring
  • Professional background removal with edge refinement
  • Premium skeleton processing with contrast enhancement
  • Face-aware compositing with intelligent split positioning
  • Advanced blending with gradient masks
  • Premium watermarking with smart positioning

Examples:
  python enhanced-photo-compositor.py photo.jpg skeleton.png
  python enhanced-photo-compositor.py photo.jpg skeleton.png --debug
  python enhanced-photo-compositor.py photo.jpg skeleton.png --split 0.6 --blend 30

Campaign: "Different faces, same foundation"
        """
    )
    
    parser.add_argument('input_image', help='Path to input photo')
    parser.add_argument('skeleton_overlay', help='Path to skeleton overlay image')
    parser.add_argument('-o', '--output', help='Output path (optional)')
    parser.add_argument('--debug', action='store_true', help='Enable debug output')
    parser.add_argument('--split', type=float, default=0.5, help='Split position (0.0-1.0)')
    parser.add_argument('--blend', type=int, default=25, help='Blend zone width in pixels')
    parser.add_argument('--opacity', type=float, default=0.85, help='Skeleton opacity')
    
    args = parser.parse_args()
    
    # Validate inputs
    if not os.path.exists(args.input_image):
        print(f"❌ Input image not found: {args.input_image}")
        return 1
    
    if not os.path.exists(args.skeleton_overlay):
        print(f"❌ Skeleton overlay not found: {args.skeleton_overlay}")
        return 1
    
    # Create enhanced compositor
    compositor = EnhancedPhotoCompositor(debug=args.debug)
    
    # Update parameters
    compositor.params['split_position'] = args.split
    compositor.params['blend_zone'] = args.blend
    compositor.params['skeleton_opacity'] = args.opacity
    
    # Process with enhanced pipeline
    success = compositor.process_image(args.input_image, args.skeleton_overlay, args.output)
    
    if success:
        print(f"\n🌟 Enhanced '{compositor.campaign_config['name']}' image ready!")
        print(f"🤝 Support: {compositor.campaign_config['website']}")
        return 0
    else:
        print("\n❌ Enhanced processing failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
