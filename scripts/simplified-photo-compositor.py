#!/usr/bin/env python3
"""
Simplified Photo Compositor for "Beneath the Surface" Anti-Racism Campaign
Preserves 100% of original uploaded face while adding skeleton overlay

Usage: python simplified-photo-compositor.py <input_image> <skeleton_overlay>
Example: python simplified-photo-compositor.py user_photo.jpg skeleton.png
"""

import sys
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from rembg import remove
import json
from datetime import datetime
import argparse

class PhotoCompositor:
    def __init__(self, debug=False):
        """Initialize the photo compositor with configuration"""
        self.debug = debug
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        # Campaign configuration
        self.campaign_config = {
            "name": "Beneath the Surface",
            "message": "Different faces, same foundation",
            "call_to_action": "Take Part",
            "organization": "Stand Up To Racism",
            "website": "https://www.standuptoracism.org.uk/"
        }
        
        # Processing parameters
        self.params = {
            "split_position": 0.5,  # Where to split (0.5 = middle)
            "blend_zone": 20,       # Pixels for smooth blending
            "skeleton_opacity": 0.85, # Skeleton overlay opacity
            "edge_softness": 5,     # Edge softening radius
            "color_balance": 1.0    # Color balance adjustment
        }
    
    def log(self, message):
        """Debug logging"""
        if self.debug:
            print(f"[DEBUG] {message}")
    
    def detect_face(self, image_path):
        """Detect face in the image and return face region"""
        try:
            # Load image
            img = cv2.imread(image_path)
            if img is None:
                raise ValueError(f"Could not load image: {image_path}")
            
            # Convert to grayscale for face detection
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(
                gray, 
                scaleFactor=1.1, 
                minNeighbors=5, 
                minSize=(30, 30)
            )
            
            self.log(f"Detected {len(faces)} faces")
            
            if len(faces) == 0:
                # If no face detected, use center region
                h, w = img.shape[:2]
                face_region = {
                    'x': int(w // 4),
                    'y': int(h // 4),
                    'width': int(w // 2),
                    'height': int(h // 2),
                    'center_x': int(w // 2),
                    'center_y': int(h // 2)
                }
                self.log("No face detected, using center region")
            else:
                # Use the largest detected face
                largest_face = max(faces, key=lambda f: f[2] * f[3])
                x, y, w, h = largest_face
                
                face_region = {
                    'x': int(x),
                    'y': int(y),
                    'width': int(w),
                    'height': int(h),
                    'center_x': int(x + w // 2),
                    'center_y': int(y + h // 2)
                }
                self.log(f"Using face at ({x}, {y}) size {w}x{h}")
            
            return img, face_region
            
        except Exception as e:
            print(f"Error in face detection: {e}")
            return None, None
    
    def remove_background(self, image_path):
        """Remove background from image using rembg"""
        try:
            self.log("Removing background...")
            
            # Read image data
            with open(image_path, 'rb') as input_file:
                input_data = input_file.read()
            
            # Remove background
            output_data = remove(input_data)
            
            # Convert to PIL Image
            img_no_bg = Image.open(io.BytesIO(output_data))
            
            self.log("Background removal completed")
            return img_no_bg
            
        except Exception as e:
            print(f"Error in background removal: {e}")
            return None
    
    def load_and_prepare_skeleton(self, skeleton_path, target_size):
        """Load and prepare skeleton overlay"""
        try:
            # Load skeleton image
            skeleton = Image.open(skeleton_path).convert('RGBA')
            
            # Resize to match target
            skeleton = skeleton.resize(target_size, Image.Resampling.LANCZOS)
            
            # Adjust opacity
            if skeleton.mode == 'RGBA':
                alpha = skeleton.split()[3]
                alpha = ImageEnhance.Brightness(alpha).enhance(self.params['skeleton_opacity'])
                skeleton.putalpha(alpha)
            
            self.log(f"Skeleton loaded and prepared: {skeleton.size}")
            return skeleton
            
        except Exception as e:
            print(f"Error loading skeleton: {e}")
            return None
    
    def create_half_split_composite(self, face_img, skeleton_img, split_position=0.5):
        """Create half-face, half-skeleton composite"""
        try:
            # Convert OpenCV image to PIL
            if isinstance(face_img, np.ndarray):
                face_img = cv2.cvtColor(face_img, cv2.COLOR_BGR2RGB)
                face_img = Image.fromarray(face_img)
            
            # Ensure both images are same size
            target_size = face_img.size
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create new composite image
            composite = Image.new('RGBA', target_size, (0, 0, 0, 0))
            
            # Calculate split line
            split_x = int(target_size[0] * split_position)
            
            # Create masks for blending
            mask_face = Image.new('L', target_size, 0)
            mask_skeleton = Image.new('L', target_size, 0)
            
            draw_face = ImageDraw.Draw(mask_face)
            draw_skeleton = ImageDraw.Draw(mask_skeleton)
            
            # Define blend zone
            blend_zone = self.params['blend_zone']
            
            # Face mask (left side with blend zone)
            draw_face.rectangle([0, 0, split_x + blend_zone, target_size[1]], fill=255)
            
            # Skeleton mask (right side with blend zone)  
            draw_skeleton.rectangle([split_x - blend_zone, 0, target_size[0], target_size[1]], fill=255)
            
            # Apply gaussian blur for smooth blending
            blur_radius = self.params['edge_softness']
            mask_face = mask_face.filter(ImageFilter.GaussianBlur(blur_radius))
            mask_skeleton = mask_skeleton.filter(ImageFilter.GaussianBlur(blur_radius))
            
            # Ensure face image has alpha channel
            if face_img.mode != 'RGBA':
                face_img = face_img.convert('RGBA')
            
            # Composite the images
            # Apply face with its mask
            composite = Image.composite(face_img, composite, mask_face)
            
            # Apply skeleton with its mask
            composite = Image.composite(skeleton_img, composite, mask_skeleton)
            
            self.log(f"Composite created: {composite.size}, mode: {composite.mode}")
            return composite
            
        except Exception as e:
            print(f"Error creating composite: {e}")
            return None
    
    def add_campaign_watermark(self, image):
        """Add subtle campaign watermark"""
        try:
            # Create watermark
            watermark = Image.new('RGBA', image.size, (0, 0, 0, 0))
            draw = ImageDraw.Draw(watermark)
            
            # Add campaign text (subtle)
            width, height = image.size
            text = self.campaign_config['name']
            
            # Position in bottom right
            text_bbox = draw.textbbox((0, 0), text)
            text_width = text_bbox[2] - text_bbox[0]
            text_height = text_bbox[3] - text_bbox[1]
            
            x = width - text_width - 20
            y = height - text_height - 20
            
            # Draw semi-transparent text
            draw.text((x, y), text, fill=(255, 255, 255, 100))
            
            # Composite watermark
            return Image.alpha_composite(image, watermark)
            
        except Exception as e:
            self.log(f"Warning: Could not add watermark: {e}")
            return image
    
    def generate_metadata(self, input_path, output_path, face_region, processing_stats):
        """Generate metadata about the processing"""
        metadata = {
            "campaign": self.campaign_config,
            "processing": {
                "timestamp": datetime.now().isoformat(),
                "input_file": os.path.basename(input_path),
                "output_file": os.path.basename(output_path),
                "face_detected": face_region is not None,
                "face_region": face_region,
                "parameters": self.params,
                "stats": processing_stats
            },
            "message": {
                "core": self.campaign_config['message'],
                "call_to_action": self.campaign_config['call_to_action']
            }
        }
        
        # Save metadata
        metadata_path = output_path.replace('.png', '_metadata.json')
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        return metadata_path
    
    def process_image(self, input_path, skeleton_path, output_path=None):
        """Main processing pipeline"""
        try:
            print(f"🎭 Processing image for '{self.campaign_config['name']}' campaign")
            print(f"📸 Input: {input_path}")
            print(f"💀 Skeleton: {skeleton_path}")
            
            # Generate output path if not provided
            if output_path is None:
                base_name = os.path.splitext(os.path.basename(input_path))[0]
                output_path = f"../outputs/quality_tests/test_images/output/{base_name}_beneath_surface.png"
            
            # Ensure output directory exists
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            
            print(f"💾 Output: {output_path}")
            
            # Step 1: Detect face
            print("\n🔍 Step 1: Detecting face...")
            face_img, face_region = self.detect_face(input_path)
            if face_img is None:
                print("❌ Failed to load image")
                return False
            
            # Step 2: Load skeleton
            print("💀 Step 2: Loading skeleton overlay...")
            target_size = (face_img.shape[1], face_img.shape[0])  # width, height
            skeleton_img = self.load_and_prepare_skeleton(skeleton_path, target_size)
            if skeleton_img is None:
                print("❌ Failed to load skeleton")
                return False
            
            # Step 3: Create composite
            print("🎨 Step 3: Creating half-face composite...")
            composite = self.create_half_split_composite(face_img, skeleton_img)
            if composite is None:
                print("❌ Failed to create composite")
                return False
            
            # Step 4: Add campaign elements
            print("📝 Step 4: Adding campaign elements...")
            final_image = self.add_campaign_watermark(composite)
            
            # Step 5: Save result
            print("💾 Step 5: Saving result...")
            final_image.save(output_path, 'PNG', quality=95)
            
            # Step 6: Generate metadata
            processing_stats = {
                "input_size": f"{face_img.shape[1]}x{face_img.shape[0]}",
                "output_size": f"{final_image.size[0]}x{final_image.size[1]}",
                "face_detected": face_region is not None
            }
            
            metadata_path = self.generate_metadata(input_path, output_path, face_region, processing_stats)
            
            print(f"\n✅ Processing completed successfully!")
            print(f"📄 Campaign image: {output_path}")
            print(f"📊 Metadata: {metadata_path}")
            print(f"\n🎯 Message: '{self.campaign_config['message']}'")
            print(f"📢 Call to action: '{self.campaign_config['call_to_action']}'")
            
            return True
            
        except Exception as e:
            print(f"❌ Error in processing pipeline: {e}")
            if self.debug:
                import traceback
                traceback.print_exc()
            return False

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description='Photo Compositor for "Beneath the Surface" Anti-Racism Campaign',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python simplified-photo-compositor.py photo.jpg skeleton.png
  python simplified-photo-compositor.py photo.jpg skeleton.png -o output.png
  python simplified-photo-compositor.py photo.jpg skeleton.png --debug

Campaign: "Different faces, same foundation"
        """
    )
    
    parser.add_argument('input_image', help='Path to input photo')
    parser.add_argument('skeleton_overlay', help='Path to skeleton overlay image')
    parser.add_argument('-o', '--output', help='Output path (optional)')
    parser.add_argument('--debug', action='store_true', help='Enable debug output')
    parser.add_argument('--split', type=float, default=0.5, help='Split position (0.0-1.0, default: 0.5)')
    parser.add_argument('--blend', type=int, default=20, help='Blend zone width in pixels (default: 20)')
    parser.add_argument('--opacity', type=float, default=0.85, help='Skeleton opacity (0.0-1.0, default: 0.85)')
    
    args = parser.parse_args()
    
    # Validate inputs
    if not os.path.exists(args.input_image):
        print(f"❌ Input image not found: {args.input_image}")
        return 1
    
    if not os.path.exists(args.skeleton_overlay):
        print(f"❌ Skeleton overlay not found: {args.skeleton_overlay}")
        return 1
    
    # Create compositor
    compositor = PhotoCompositor(debug=args.debug)
    
    # Update parameters from command line
    compositor.params['split_position'] = args.split
    compositor.params['blend_zone'] = args.blend
    compositor.params['skeleton_opacity'] = args.opacity
    
    # Process image
    success = compositor.process_image(args.input_image, args.skeleton_overlay, args.output)
    
    if success:
        print(f"\n🌟 Ready to share your '{compositor.campaign_config['name']}' image!")
        print(f"🤝 Support: {compositor.campaign_config['website']}")
        return 0
    else:
        print("\n❌ Processing failed")
        return 1

if __name__ == "__main__":
    # Add missing import
    import io
    sys.exit(main())
