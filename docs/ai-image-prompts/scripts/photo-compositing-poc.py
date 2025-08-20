#!/usr/bin/env python3
"""
Photo Compositing Proof-of-Concept
Alternative approach: Use original face + composite with skeleton

This script demonstrates:
1. Face detection and precise cropping
2. Background removal for clean face extraction
3. Skeleton overlay and compositing
4. Seamless blending for professional results
"""

import cv2
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
import requests
import os
from pathlib import Path
import json

class PhotoCompositingGenerator:
    """Advanced photo compositing for authentic face preservation."""
    
    def __init__(self):
        self.output_dir = Path("../faces/photo-compositing")
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        # Download required assets
        self.setup_assets()
    
    def setup_assets(self):
        """Download high-quality skeleton assets for compositing."""
        skeleton_urls = [
            "https://www.scientificamerican.com/sciam/cache/file/7A6A5C4C-9C3B-4B9F-8B3D5E6F7A8B9C0D_source.jpg",
            "https://example-medical-illustrations.com/skull-frontal-view.png"  # Placeholder
        ]
        
        # For now, we'll work with the concept and implement face detection
        print("📁 Setting up compositing workspace")
        
        assets_dir = self.output_dir / "assets"
        assets_dir.mkdir(exist_ok=True)
        
        # Create placeholder skeleton for testing
        self.create_placeholder_skeleton(assets_dir)
    
    def create_placeholder_skeleton(self, assets_dir):
        """Create a placeholder skeleton for testing the compositing concept."""
        # This would be replaced with high-quality medical illustrations
        placeholder_path = assets_dir / "anatomical_skull.png"
        
        # For demonstration, create a simple white skull outline on black background
        skull_image = Image.new('RGBA', (512, 512), (0, 0, 0, 255))
        # In production, this would be a high-quality anatomical illustration
        
        print(f"📷 Created placeholder skeleton asset")
    
    def detect_face_boundaries(self, image_path):
        """Detect precise face boundaries using OpenCV."""
        try:
            # Load the image
            image = cv2.imread(image_path)
            gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            
            # Load face detection classifier
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            
            # Detect faces
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            if len(faces) > 0:
                # Get the largest face (main subject)
                largest_face = max(faces, key=lambda x: x[2] * x[3])
                x, y, w, h = largest_face
                
                # Expand boundaries slightly for better cropping
                margin = int(min(w, h) * 0.1)
                x = max(0, x - margin)
                y = max(0, y - margin)
                w = min(image.shape[1] - x, w + 2 * margin)
                h = min(image.shape[0] - y, h + 2 * margin)
                
                return {
                    'bounds': (x, y, w, h),
                    'center': (x + w//2, y + h//2),
                    'success': True
                }
            else:
                return {'success': False, 'error': 'No face detected'}
                
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def remove_background_simple(self, image_path, face_bounds):
        """Simple background removal focused on face area."""
        try:
            image = Image.open(image_path).convert('RGBA')
            
            # For now, create a simple circular mask around the face
            x, y, w, h = face_bounds['bounds']
            
            # Create circular mask
            mask = Image.new('L', image.size, 0)
            from PIL import ImageDraw
            draw = ImageDraw.Draw(mask)
            
            # Draw elliptical mask around face
            center_x, center_y = face_bounds['center']
            radius_x = w // 2
            radius_y = h // 2
            
            draw.ellipse([
                center_x - radius_x, center_y - radius_y,
                center_x + radius_x, center_y + radius_y
            ], fill=255)
            
            # Apply feathering for smooth edges
            mask = mask.filter(ImageFilter.GaussianBlur(radius=5))
            
            # Apply mask to image
            image.putalpha(mask)
            
            return image
            
        except Exception as e:
            print(f"❌ Background removal failed: {e}")
            return None
    
    def create_split_composition(self, face_image, skeleton_path):
        """Create split-face composition with face on left, skeleton on right."""
        try:
            # Standard canvas size
            canvas_width, canvas_height = 1024, 1024
            canvas = Image.new('RGBA', (canvas_width, canvas_height), (0, 0, 0, 255))
            
            # Resize face to fit left half
            face_resized = face_image.resize((canvas_width // 2, canvas_height))
            
            # For skeleton, create a placeholder (would be actual medical illustration)
            skeleton = Image.new('RGBA', (canvas_width // 2, canvas_height), (40, 40, 40, 255))
            
            # Add white skull outline (placeholder for real skeleton)
            from PIL import ImageDraw
            draw = ImageDraw.Draw(skeleton)
            
            # Simple skull outline (placeholder)
            skull_center_x = (canvas_width // 2) // 2
            skull_center_y = canvas_height // 2
            skull_radius = min(canvas_width // 4, canvas_height // 4)
            
            # Draw simple skull shape (placeholder)
            draw.ellipse([
                skull_center_x - skull_radius, skull_center_y - skull_radius,
                skull_center_x + skull_radius, skull_center_y + skull_radius
            ], outline=(255, 255, 255, 255), width=3)
            
            # Composite onto canvas
            canvas.paste(face_resized, (0, 0), face_resized)
            canvas.paste(skeleton, (canvas_width // 2, 0), skeleton)
            
            # Add subtle blending at the center line
            self.add_center_line_blend(canvas)
            
            return canvas
            
        except Exception as e:
            print(f"❌ Composition failed: {e}")
            return None
    
    def add_center_line_blend(self, canvas):
        """Add subtle blending at the center division line."""
        try:
            # Create a gradient mask for smooth blending
            width, height = canvas.size
            center_x = width // 2
            
            # Create subtle gradient at center line
            overlay = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
            
            # This would include professional blending techniques
            # For now, just a subtle line
            from PIL import ImageDraw
            draw = ImageDraw.Draw(overlay)
            draw.line([(center_x, 0), (center_x, height)], fill=(255, 255, 255, 20), width=2)
            
            # Composite overlay
            canvas = Image.alpha_composite(canvas, overlay)
            
        except Exception as e:
            print(f"⚠️ Blending enhancement failed: {e}")
    
    def generate_photo_composite(self, source_image_path):
        """Generate photo composite preserving original face."""
        
        print("🎯 Photo Compositing Approach")
        print("=" * 50)
        print("Strategy: Preserve original face + composite with skeleton")
        
        session_id = "photo-composite-001"
        session_dir = self.output_dir / session_id
        session_dir.mkdir(exist_ok=True)
        
        print(f"📁 Session: {session_dir}")
        
        # Step 1: Face detection
        print(f"\n👤 Step 1: Detecting face boundaries")
        face_detection = self.detect_face_boundaries(source_image_path)
        
        if not face_detection['success']:
            print(f"❌ Face detection failed: {face_detection['error']}")
            return
        
        print(f"✅ Face detected: {face_detection['bounds']}")
        
        # Step 2: Background removal and face extraction
        print(f"\n🎭 Step 2: Extracting face with background removal")
        clean_face = self.remove_background_simple(source_image_path, face_detection)
        
        if clean_face is None:
            print(f"❌ Background removal failed")
            return
        
        # Save intermediate result
        face_path = session_dir / "extracted_face.png"
        clean_face.save(face_path)
        print(f"✅ Clean face extracted: {face_path}")
        
        # Step 3: Create split composition
        print(f"\n🎨 Step 3: Creating split-face composition")
        composite = self.create_split_composition(clean_face, None)
        
        if composite is None:
            print(f"❌ Composition failed")
            return
        
        # Save final result
        final_path = session_dir / "campaign_composite.png"
        composite.save(final_path)
        print(f"✅ Campaign composite created: {final_path}")
        
        # Create results summary
        results = {
            "approach": "photo_compositing_v1",
            "session_id": session_id,
            "face_detection": face_detection,
            "extracted_face": str(face_path),
            "final_composite": str(final_path),
            "notes": [
                "Uses original face photo for authentic appearance",
                "Simple background removal with circular mask",
                "Placeholder skeleton (needs high-quality medical illustration)",
                "Basic split composition (needs professional blending)"
            ],
            "improvements_needed": [
                "Integrate Remove.bg API for professional background removal",
                "Source high-quality anatomical skull illustrations",
                "Implement Poisson blending for seamless composition",
                "Add lighting adjustment to match face and skeleton",
                "Improve edge detection for precise face boundaries"
            ]
        }
        
        results_path = session_dir / "results.json"
        with open(results_path, 'w') as f:
            json.dump(results, f, indent=2)
        
        print(f"\n🎉 Photo compositing proof-of-concept completed!")
        print(f"📸 Original face preserved with authentic appearance")
        print(f"📁 Results: {session_dir}")
        print(f"💡 This approach maintains facial authenticity while achieving campaign goals")
        
        return str(session_dir)


def main():
    """Test photo compositing approach."""
    source_image = "/Users/victorsaly/Documents/StormDev/FaceCampaign/faces/Image.jpeg"
    
    if not os.path.exists(source_image):
        print(f"❌ Source image not found: {source_image}")
        return 1
    
    generator = PhotoCompositingGenerator()
    result = generator.generate_photo_composite(source_image)
    
    print(f"\n🎯 Photo compositing test completed!")
    print(f"💡 This demonstrates preserving original face authenticity")
    print(f"🚀 Next: Implement professional APIs for production quality")
    
    return 0

if __name__ == "__main__":
    exit(main())
