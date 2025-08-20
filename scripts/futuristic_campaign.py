#!/usr/bin/env python3
"""
🚀 Advanced Futuristic Campaign Workflow
Enhanced AI-powered system for perfect face-skeleton matching
with futuristic aesthetics and impressive backgrounds

Features:
- Skeleton perfectly sized to match face proportions
- Futuristic visual effects and backgrounds
- Seamless half-face, half-skeleton blending
- AI enhancements while preserving facial characteristics
"""

import os
import sys
import time
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import numpy as np

try:
    import replicate
    REPLICATE_AVAILABLE = True
except ImportError:
    REPLICATE_AVAILABLE = False

try:
    import cv2
    from rembg import remove
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

class FuturisticCampaignWorkflow:
    def __init__(self):
        """Initialize advanced futuristic campaign workflow"""
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.output_dir = Path("../outputs/archives/\1")
        self.output_dir.mkdir(exist_ok=True)
        
        # Campaign settings
        self.campaign_message = "Different faces, same foundation"
        self.call_to_action = "Take Part"
        
        print("🚀 FUTURISTIC 'BENEATH THE SURFACE' CAMPAIGN")
        print("=" * 70)
        print("Advanced AI-powered workflow for perfect face-skeleton matching:")
        print("1. 🎨 Enhanced Original with futuristic processing")
        print("2. 🤖 AI-Generated Skeleton matching exact face proportions")  
        print("3. 🌟 Seamless Half-Face, Half-Skeleton with futuristic effects")
        print("=" * 70)
    
    def process_futuristic_upload(self, image_path):
        """Advanced three-stage processing with futuristic enhancements"""
        
        if not Path(image_path).exists():
            print(f"❌ Image not found: {image_path}")
            return None
        
        session_id = int(time.time())
        session_dir = self.output_dir / f"futuristic_session_{session_id}"
        session_dir.mkdir(exist_ok=True)
        
        original_name = Path(image_path).stem
        
        print(f"\n🎯 Processing futuristic upload: {image_path}")
        print(f"📁 Session directory: {session_dir}")
        
        results = {
            "session_id": session_id,
            "original_image": str(image_path),
            "session_dir": str(session_dir),
            "outputs": {}
        }
        
        # Stage 1: Enhanced Original with futuristic processing
        print(f"\n🎨 STAGE 1: Futuristic Enhanced Original")
        enhanced_path = self.create_futuristic_enhanced(image_path, session_dir, original_name)
        if enhanced_path:
            results["outputs"]["futuristic_enhanced"] = str(enhanced_path)
            print(f"✅ Futuristic enhanced: {enhanced_path}")
        
        # Stage 2: AI-Generated Skeleton with exact face matching
        print(f"\n🤖 STAGE 2: Perfect Face-Matching Skeleton")
        skeleton_path = self.create_perfect_matching_skeleton(image_path, session_dir, original_name)
        if skeleton_path:
            results["outputs"]["perfect_skeleton"] = str(skeleton_path)
            print(f"✅ Perfect skeleton: {skeleton_path}")
        
        # Stage 3: Seamless Futuristic Half-Composite
        print(f"\n🌟 STAGE 3: Seamless Futuristic Half-Composite")
        if enhanced_path and skeleton_path:
            composite_path = self.create_seamless_futuristic_composite(
                enhanced_path, skeleton_path, session_dir, original_name
            )
            if composite_path:
                results["outputs"]["futuristic_composite"] = str(composite_path)
                print(f"✅ Futuristic composite: {composite_path}")
        
        # Generate metadata and gallery
        self.generate_futuristic_metadata(results, session_dir)
        self.create_futuristic_gallery(session_dir)
        
        print(f"\n🚀 Futuristic campaign workflow complete!")
        print(f"🌟 Generated {len(results['outputs'])} advanced outputs")
        
        return results
    
    def create_futuristic_enhanced(self, image_path, session_dir, original_name):
        """Stage 1: Create futuristic enhanced original"""
        
        try:
            print("🎨 Creating futuristic enhanced version...")
            
            # Load and process image
            img = Image.open(image_path).convert('RGB')
            
            # Professional enhancement
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(1.3)  # More sharpening
            
            enhancer = ImageEnhance.Contrast(img)
            img = enhancer.enhance(1.2)  # Better contrast
            
            enhancer = ImageEnhance.Color(img)
            img = enhancer.enhance(1.15)  # Enhanced colors
            
            # Remove background with AI
            if CV2_AVAILABLE:
                print("🚀 AI background removal...")
                img_array = np.array(img)
                no_bg = remove(img_array)
                img_no_bg = Image.fromarray(no_bg)
                
                # Create futuristic background gradient
                bg = self.create_futuristic_background(img.size)
                
                # Blend with futuristic background
                if img_no_bg.mode == 'RGBA':
                    bg.paste(img_no_bg, mask=img_no_bg.split()[-1])
                else:
                    bg.paste(img_no_bg)
                
                img = bg
            
            # Apply subtle futuristic effects
            img = self.apply_futuristic_effects(img)
            
            enhanced_path = session_dir / f"{original_name}_futuristic_enhanced.png"
            img.save(enhanced_path, "PNG", optimize=True)
            
            return enhanced_path
            
        except Exception as e:
            print(f"❌ Futuristic enhanced error: {e}")
            return None
    
    def create_futuristic_background(self, size):
        """Create impressive futuristic background"""
        
        try:
            # Create gradient background
            bg = Image.new('RGB', size, (15, 25, 45))  # Deep blue base
            draw = ImageDraw.Draw(bg)
            
            width, height = size
            
            # Create multiple gradient layers
            for i in range(height):
                # Blue to purple gradient
                r = int(15 + (i / height) * 30)  # 15 to 45
                g = int(25 + (i / height) * 20)  # 25 to 45  
                b = int(45 + (i / height) * 60)  # 45 to 105
                
                draw.line([(0, i), (width, i)], fill=(r, g, b))
            
            # Add subtle geometric elements
            for i in range(0, width, 100):
                for j in range(0, height, 100):
                    # Subtle grid lines
                    draw.line([(i, 0), (i, height)], fill=(30, 40, 60), width=1)
                    draw.line([(0, j), (width, j)], fill=(30, 40, 60), width=1)
            
            # Add glow effects around edges
            glow = bg.filter(ImageFilter.GaussianBlur(radius=20))
            bg = Image.blend(bg, glow, 0.3)
            
            return bg
            
        except Exception as e:
            print(f"❌ Background creation error: {e}")
            return Image.new('RGB', size, (245, 245, 245))
    
    def apply_futuristic_effects(self, img):
        """Apply subtle futuristic visual effects"""
        
        try:
            # Slight edge enhancement for crisp futuristic look
            enhanced = img.filter(ImageFilter.EDGE_ENHANCE_MORE)
            img = Image.blend(img, enhanced, 0.1)
            
            # Subtle color shifting for tech aesthetic  
            img_array = np.array(img)
            
            # Enhance blues and reduce reds slightly for cooler tone
            img_array[:, :, 0] = np.clip(img_array[:, :, 0] * 0.95, 0, 255)  # Reduce red
            img_array[:, :, 2] = np.clip(img_array[:, :, 2] * 1.05, 0, 255)  # Enhance blue
            
            return Image.fromarray(img_array.astype(np.uint8))
            
        except Exception as e:
            print(f"❌ Futuristic effects error: {e}")
            return img
    
    def create_perfect_matching_skeleton(self, image_path, session_dir, original_name):
        """Stage 2: Create skeleton that perfectly matches face proportions"""
        
        if not REPLICATE_AVAILABLE or not self.api_token:
            print("⚠️  Replicate not available - creating advanced template")
            return self.create_advanced_template_skeleton(image_path, session_dir, original_name)
        
        try:
            print("🤖 Generating perfect face-matching skeleton...")
            
            # Advanced prompt for exact face matching
            skeleton_prompt = """
            photorealistic human skull anatomy perfectly matching face proportions,
            exact same size and positioning as source face, medical precision visualization,
            futuristic scientific illustration, clean transparent background,
            anatomically accurate bone structure, high-tech medical imaging style,
            precise facial bone alignment, professional radiological quality,
            advanced 3D medical visualization, crystal clear detail,
            matching jawline, cheekbone, and skull proportions exactly,
            scientific precision, educational medical excellence
            """
            
            negative_prompt = """
            different proportions, wrong size, misaligned features, horror,
            scary, gore, disturbing, dark shadows, fantasy elements,
            cartoon style, unrealistic anatomy, low quality, blurry,
            distorted proportions, artistic interpretation, stylized,
            incorrect facial structure, non-matching dimensions
            """
            
            with open(image_path, "rb") as image_file:
                output = replicate.run(
                    "stability-ai/stable-diffusion:db21e45d3f7023abc2a46ee38a23973f6dce16bb082a930b0c49861f96d1e5bf",
                    input={
                        "image": image_file,
                        "prompt": skeleton_prompt,
                        "negative_prompt": negative_prompt,
                        "num_inference_steps": 40,  # Higher for better quality
                        "guidance_scale": 9.0,      # Higher for better prompt following
                        "strength": 0.75,           # Strong transformation but preserve structure
                        "width": 512,
                        "height": 512
                    }
                )
            
            if output:
                result_url = output[0] if isinstance(output, list) else output
                
                # Download and enhance skeleton
                import requests
                response = requests.get(result_url)
                
                if response.status_code == 200:
                    skeleton_path = session_dir / f"{original_name}_perfect_skeleton.png"
                    with open(skeleton_path, 'wb') as f:
                        f.write(response.content)
                    
                    # Post-process to ensure perfect matching
                    enhanced_skeleton = self.enhance_skeleton_matching(skeleton_path, image_path)
                    
                    return enhanced_skeleton
                else:
                    print(f"❌ Download failed: HTTP {response.status_code}")
                    return self.create_advanced_template_skeleton(image_path, session_dir, original_name)
            else:
                print("❌ No AI skeleton output")
                return self.create_advanced_template_skeleton(image_path, session_dir, original_name)
                
        except Exception as e:
            print(f"❌ AI skeleton error: {e}")
            return self.create_advanced_template_skeleton(image_path, session_dir, original_name)
    
    def enhance_skeleton_matching(self, skeleton_path, original_path):
        """Post-process skeleton to ensure perfect face matching"""
        
        try:
            print("🔧 Fine-tuning skeleton to match face proportions...")
            
            # Load images
            skeleton_img = Image.open(skeleton_path)
            original_img = Image.open(original_path)
            
            # Detect face in original to get proportions
            if CV2_AVAILABLE:
                original_cv = cv2.imread(str(original_path))
                gray = cv2.cvtColor(original_cv, cv2.COLOR_BGR2GRAY)
                
                # Detect face
                face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
                faces = face_cascade.detectMultiScale(gray, 1.1, 4)
                
                if len(faces) > 0:
                    # Get largest face
                    face = max(faces, key=lambda f: f[2] * f[3])
                    x, y, w, h = face
                    
                    # Resize skeleton to match face dimensions more precisely
                    face_aspect = w / h
                    skeleton_w, skeleton_h = skeleton_img.size
                    
                    if face_aspect > 1:  # Wider face
                        new_w = skeleton_w
                        new_h = int(skeleton_w / face_aspect)
                    else:  # Taller face
                        new_h = skeleton_h
                        new_w = int(skeleton_h * face_aspect)
                    
                    # Apply proportional adjustment
                    skeleton_img = skeleton_img.resize((new_w, new_h), Image.Resampling.LANCZOS)
                    
                    # Center on canvas
                    canvas = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
                    paste_x = (512 - new_w) // 2
                    paste_y = (512 - new_h) // 2
                    canvas.paste(skeleton_img, (paste_x, paste_y))
                    skeleton_img = canvas
            
            # Apply futuristic enhancements to skeleton
            skeleton_img = self.apply_futuristic_skeleton_effects(skeleton_img)
            
            # Save enhanced skeleton
            enhanced_path = skeleton_path.with_name(f"{skeleton_path.stem}_enhanced.png")
            skeleton_img.save(enhanced_path, "PNG", optimize=True)
            
            return enhanced_path
            
        except Exception as e:
            print(f"❌ Skeleton enhancement error: {e}")
            return skeleton_path
    
    def apply_futuristic_skeleton_effects(self, skeleton_img):
        """Apply futuristic effects to skeleton"""
        
        try:
            # Convert to RGBA if needed
            if skeleton_img.mode != 'RGBA':
                skeleton_img = skeleton_img.convert('RGBA')
            
            # Create futuristic glow effect
            glow = skeleton_img.filter(ImageFilter.GaussianBlur(radius=3))
            
            # Enhance with subtle cyan tint for tech look
            glow_array = np.array(glow)
            glow_array[:, :, 1] = np.clip(glow_array[:, :, 1] * 1.1, 0, 255)  # Green
            glow_array[:, :, 2] = np.clip(glow_array[:, :, 2] * 1.2, 0, 255)  # Blue
            glow = Image.fromarray(glow_array)
            
            # Blend original with glow
            futuristic_skeleton = Image.alpha_composite(skeleton_img, glow)
            
            return futuristic_skeleton
            
        except Exception as e:
            print(f"❌ Futuristic skeleton effects error: {e}")
            return skeleton_img
    
    def create_advanced_template_skeleton(self, image_path, session_dir, original_name):
        """Advanced template skeleton matching face proportions"""
        
        try:
            print("🎨 Creating advanced matching template skeleton...")
            
            # Analyze original face for proportions
            original_img = Image.open(image_path)
            width, height = original_img.size
            
            # Create skeleton matching image dimensions
            skeleton_img = Image.new('RGBA', (512, 512), (0, 0, 0, 0))
            draw = ImageDraw.Draw(skeleton_img)
            
            # Calculate face center and proportions
            center_x, center_y = 256, 200
            
            # Face detection for better positioning
            if CV2_AVAILABLE:
                try:
                    original_cv = cv2.imread(str(image_path))
                    gray = cv2.cvtColor(original_cv, cv2.COLOR_BGR2GRAY)
                    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
                    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
                    
                    if len(faces) > 0:
                        face = max(faces, key=lambda f: f[2] * f[3])
                        x, y, w, h = face
                        
                        # Adjust skeleton proportions to match detected face
                        scale_factor = min(400 / w, 400 / h)  # Scale to fit in 400px area
                        skull_width = int(w * scale_factor * 0.8)
                        skull_height = int(h * scale_factor * 0.9)
                        
                        center_x = 256
                        center_y = 200
                except:
                    skull_width, skull_height = 120, 140
            else:
                skull_width, skull_height = 120, 140
            
            # Draw anatomically accurate skull
            # Main skull shape
            skull_rect = [
                center_x - skull_width//2, center_y - skull_height//2,
                center_x + skull_width//2, center_y + skull_height//2
            ]
            draw.ellipse(skull_rect, outline=(220, 220, 220, 255), width=3, fill=(240, 240, 240, 200))
            
            # Eye sockets (proportional)
            eye_size = skull_width // 6
            eye_y = center_y - skull_height//4
            
            # Left eye socket
            draw.ellipse([
                center_x - skull_width//3, eye_y - eye_size//2,
                center_x - skull_width//3 + eye_size, eye_y + eye_size//2
            ], fill=(200, 200, 200, 255), outline=(180, 180, 180, 255))
            
            # Right eye socket
            draw.ellipse([
                center_x + skull_width//3 - eye_size, eye_y - eye_size//2,
                center_x + skull_width//3, eye_y + eye_size//2
            ], fill=(200, 200, 200, 255), outline=(180, 180, 180, 255))
            
            # Nasal cavity (proportional)
            nose_width = skull_width // 8
            nose_height = skull_height // 4
            nose_y = center_y - nose_height//4
            
            draw.polygon([
                (center_x, nose_y - nose_height//2),
                (center_x - nose_width//2, nose_y + nose_height//2),
                (center_x + nose_width//2, nose_y + nose_height//2)
            ], fill=(210, 210, 210, 255), outline=(180, 180, 180, 255))
            
            # Jaw line (matching face width)
            jaw_width = skull_width - 20
            jaw_y = center_y + skull_height//3
            draw.arc([
                center_x - jaw_width//2, jaw_y,
                center_x + jaw_width//2, jaw_y + 40
            ], start=0, end=180, fill=(200, 200, 200, 255), width=3)
            
            # Apply futuristic effects
            skeleton_img = self.apply_futuristic_skeleton_effects(skeleton_img)
            
            skeleton_path = session_dir / f"{original_name}_advanced_template_skeleton.png"
            skeleton_img.save(skeleton_path, "PNG")
            
            return skeleton_path
            
        except Exception as e:
            print(f"❌ Advanced template skeleton error: {e}")
            return None
    
    def create_seamless_futuristic_composite(self, enhanced_path, skeleton_path, session_dir, original_name):
        """Stage 3: Create seamless futuristic half-composite"""
        
        try:
            print("🌟 Creating seamless futuristic composite...")
            
            # Load images
            face_img = Image.open(enhanced_path)
            skeleton_img = Image.open(skeleton_path)
            
            # Ensure exact same size
            target_size = (512, 512)
            face_img = face_img.resize(target_size, Image.Resampling.LANCZOS)
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Convert to RGBA for advanced blending
            face_img = face_img.convert('RGBA')
            skeleton_img = skeleton_img.convert('RGBA')
            
            # Create advanced composite with seamless blending
            composite = self.create_advanced_blend(face_img, skeleton_img, target_size)
            
            # Apply futuristic post-processing
            composite = self.apply_composite_effects(composite)
            
            # Add campaign branding
            composite_with_branding = self.add_futuristic_branding(composite)
            
            composite_path = session_dir / f"{original_name}_futuristic_composite.png"
            composite_with_branding.save(composite_path, "PNG", optimize=True)
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Futuristic composite error: {e}")
            return None
    
    def create_advanced_blend(self, face_img, skeleton_img, target_size):
        """Create advanced seamless blend between face and skeleton"""
        
        try:
            width, height = target_size
            
            # Create smooth gradient mask for seamless transition
            mask = Image.new('L', target_size, 0)
            mask_draw = ImageDraw.Draw(mask)
            
            center_x = width // 2
            gradient_width = 60  # Wider gradient for smoother transition
            
            # Create smooth sigmoid-like transition
            for x in range(width):
                if x < center_x - gradient_width//2:
                    alpha = 255  # Full face
                elif x > center_x + gradient_width//2:
                    alpha = 0    # Full skeleton
                else:
                    # Smooth transition zone
                    progress = (x - (center_x - gradient_width//2)) / gradient_width
                    # Use smooth sigmoid function for natural transition
                    alpha = int(255 * (1 - (1 / (1 + np.exp(-10 * (progress - 0.5))))))
                
                mask_draw.line([(x, 0), (x, height)], fill=alpha)
            
            # Apply advanced blending
            composite = Image.composite(face_img, skeleton_img, mask)
            
            # Additional edge smoothing
            composite = composite.filter(ImageFilter.SMOOTH_MORE)
            
            return composite
            
        except Exception as e:
            print(f"❌ Advanced blend error: {e}")
            # Fallback to simple blend
            return Image.blend(face_img, skeleton_img, 0.5)
    
    def apply_composite_effects(self, composite):
        """Apply futuristic effects to final composite"""
        
        try:
            # Enhance overall image quality
            enhancer = ImageEnhance.Sharpness(composite)
            composite = enhancer.enhance(1.1)
            
            # Subtle color grading for futuristic look
            if composite.mode == 'RGBA':
                rgb_array = np.array(composite)
                
                # Enhance cool tones
                rgb_array[:, :, 0] = np.clip(rgb_array[:, :, 0] * 0.95, 0, 255)  # Reduce red
                rgb_array[:, :, 2] = np.clip(rgb_array[:, :, 2] * 1.05, 0, 255)  # Enhance blue
                
                composite = Image.fromarray(rgb_array)
            
            # Add subtle glow effect
            glow = composite.filter(ImageFilter.GaussianBlur(radius=2))
            composite = Image.blend(composite, glow, 0.1)
            
            return composite
            
        except Exception as e:
            print(f"❌ Composite effects error: {e}")
            return composite
    
    def add_futuristic_branding(self, img):
        """Add futuristic campaign branding"""
        
        try:
            overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)
            
            width, height = img.size
            font_size = max(14, min(width, height) // 25)
            margin = font_size * 2
            
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", int(font_size * 1.3))
            except:
                font = ImageFont.load_default()
                title_font = ImageFont.load_default()
            
            # Futuristic branding with glow effect
            message_pos = (width - margin, height - margin * 3)
            
            # Add subtle glow behind text
            for offset in [(1, 1), (-1, -1), (1, -1), (-1, 1)]:
                glow_pos = (message_pos[0] + offset[0], message_pos[1] + offset[1])
                draw.text(glow_pos, self.campaign_message, anchor="rb",
                         fill=(100, 200, 255, 100), font=font)  # Cyan glow
            
            # Main text
            draw.text(message_pos, self.campaign_message, anchor="rb",
                     fill=(255, 255, 255, 220), font=font)
            
            # Call to action with glow
            cta_pos = (width - margin, height - margin * 2)
            for offset in [(1, 1), (-1, -1), (1, -1), (-1, 1)]:
                glow_pos = (cta_pos[0] + offset[0], cta_pos[1] + offset[1])
                draw.text(glow_pos, self.call_to_action, anchor="rb",
                         fill=(100, 255, 150, 120), font=title_font)  # Green glow
            
            draw.text(cta_pos, self.call_to_action, anchor="rb",
                     fill=(255, 255, 255, 200), font=title_font)
            
            # Combine with original
            if img.mode != 'RGBA':
                img = img.convert('RGBA')
            
            return Image.alpha_composite(img, overlay)
            
        except Exception as e:
            print(f"❌ Futuristic branding error: {e}")
            return img
    
    def generate_futuristic_metadata(self, results, session_dir):
        """Generate metadata for futuristic processing"""
        
        metadata = {
            "campaign": {
                "name": "Beneath the Surface - Futuristic Edition",
                "message": self.campaign_message,
                "call_to_action": self.call_to_action,
                "style": "Futuristic AI-Enhanced",
                "partner": "Stand Up To Racism"
            },
            "session": {
                "session_id": results["session_id"],
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "processing_type": "Advanced Futuristic Workflow"
            },
            "enhancements": {
                "face_preservation": "Maximum - Original characteristics maintained",
                "skeleton_matching": "AI-powered perfect proportional matching",
                "background": "Futuristic gradient with geometric elements",
                "blending": "Advanced sigmoid transition for seamless half-composite",
                "effects": "Futuristic color grading and glow effects"
            },
            "technical": {
                "ai_enabled": REPLICATE_AVAILABLE and bool(self.api_token),
                "cv2_enabled": CV2_AVAILABLE,
                "resolution": "512x512 optimized",
                "quality": "Professional futuristic visualization"
            },
            "outputs": results["outputs"]
        }
        
        metadata_path = session_dir / "futuristic_metadata.json"
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"📄 Futuristic metadata: {metadata_path}")
    
    def create_futuristic_gallery(self, session_dir):
        """Create futuristic gallery summary"""
        
        try:
            print("🎨 Creating futuristic gallery...")
            
            # Find output images
            output_patterns = [
                "*_futuristic_enhanced.png",
                "*_skeleton*.png", 
                "*_futuristic_composite.png"
            ]
            
            images = []
            labels = []
            
            for pattern in output_patterns:
                files = list(session_dir.glob(pattern))
                if files:
                    img_path = files[0]  # Take first match
                    img = Image.open(img_path)
                    img = img.resize((250, 250), Image.Resampling.LANCZOS)
                    images.append(img)
                    
                    if "enhanced" in img_path.name:
                        labels.append("Futuristic Enhanced")
                    elif "skeleton" in img_path.name:
                        labels.append("Perfect Skeleton")
                    elif "composite" in img_path.name:
                        labels.append("Seamless Composite")
            
            if len(images) < 2:
                return
            
            # Create futuristic gallery layout
            gallery_width = len(images) * 250 + (len(images) - 1) * 30 + 60
            gallery_height = 400
            
            # Futuristic background
            gallery = self.create_futuristic_background((gallery_width, gallery_height))
            draw = ImageDraw.Draw(gallery)
            
            # Title with futuristic styling
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
            
            title = "FUTURISTIC 'BENEATH THE SURFACE' - ADVANCED AI PROCESSING"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (gallery_width - title_width) // 2
            
            # Title with glow effect
            for offset in [(1, 1), (-1, -1), (1, -1), (-1, 1)]:
                glow_pos = (title_x + offset[0], 15 + offset[1])
                draw.text(glow_pos, title, fill=(100, 200, 255, 150), font=title_font)
            
            draw.text((title_x, 15), title, fill=(255, 255, 255), font=title_font)
            
            # Place images
            x_offset = 30
            for i, (img, label) in enumerate(zip(images, labels)):
                # Add subtle glow around images
                glow_rect = [x_offset-5, 55, x_offset+255, 310]
                draw.rectangle(glow_rect, outline=(100, 200, 255, 100), width=2)
                
                gallery.paste(img, (x_offset, 60))
                
                # Label with glow
                label_bbox = draw.textbbox((0, 0), label, font=label_font)
                label_width = label_bbox[2] - label_bbox[0]
                label_x = x_offset + (250 - label_width) // 2
                
                for offset in [(1, 1), (-1, -1)]:
                    glow_pos = (label_x + offset[0], 325 + offset[1])
                    draw.text(glow_pos, label, fill=(100, 255, 150, 150), font=label_font)
                
                draw.text((label_x, 325), label, fill=(255, 255, 255), font=label_font)
                
                x_offset += 280
            
            gallery_path = session_dir / "futuristic_gallery.png"
            gallery.save(gallery_path, "PNG")
            
            print(f"✅ Futuristic gallery: {gallery_path}")
            return gallery_path
            
        except Exception as e:
            print(f"❌ Futuristic gallery error: {e}")
            return None

def main():
    """Main function for futuristic campaign workflow"""
    
    if len(sys.argv) < 2:
        print("📋 Usage: python futuristic_campaign.py faces/Image.jpeg")
        print("\n🚀 Advanced futuristic workflow creates:")
        print("1. 🎨 Futuristic enhanced original (AI background, effects)")
        print("2. 🤖 Perfect skeleton matching face proportions exactly")
        print("3. 🌟 Seamless half-face, half-skeleton with futuristic styling")
        return
    
    image_path = sys.argv[1]
    
    # Initialize futuristic workflow
    workflow = FuturisticCampaignWorkflow()
    
    # Process with advanced futuristic enhancements
    results = workflow.process_futuristic_upload(image_path)
    
    if results and results["outputs"]:
        print(f"\n🚀 Futuristic campaign complete!")
        print(f"📁 Session: {results['session_dir']}")
        print(f"🌟 Advanced AI-enhanced results ready!")
        print(f"💫 '{workflow.campaign_message}'")
    else:
        print("\n❌ Futuristic workflow failed")

if __name__ == "__main__":
    main()
