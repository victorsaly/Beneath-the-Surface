#!/usr/bin/env python3
"""
🎭 Three-Stage Campaign Generator
Complete workflow for 'Beneath the Surface' anti-racism campaign

User uploads face → Three outputs:
1. Enhanced original (background removed, improved)
2. Matching realistic skeleton 
3. Half face, half skeleton composite

Usage: python campaign_workflow.py faces/Image.jpeg
"""

import os
import sys
import time
import json
import shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import subprocess

# Check for required packages
try:
    import replicate
    REPLICATE_AVAILABLE = True
except ImportError:
    REPLICATE_AVAILABLE = False

try:
    import cv2
    import numpy as np
    from rembg import remove
    CV2_AVAILABLE = True
except ImportError:
    CV2_AVAILABLE = False

class CampaignWorkflow:
    def __init__(self):
        """Initialize the three-stage campaign workflow"""
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.output_dir = Path("../outputs/archives/campaign_output")
        self.output_dir.mkdir(exist_ok=True)
        
        # Campaign branding
        self.campaign_message = "Different faces, same foundation"
        self.call_to_action = "Take Part"
        self.partner_org = "Stand Up To Racism"
        self.partner_url = "https://www.standuptoracism.org.uk/"
        
        print("🎭 'Beneath the Surface' Campaign Workflow")
        print("=" * 60)
        print("Creating three-stage output for anti-racism campaign:")
        print("1. 🖼️  Enhanced Original (background removed, improved)")
        print("2. 💀 Matching Realistic Skeleton")  
        print("3. 🎭 Half Face, Half Skeleton Composite")
        print("=" * 60)
    
    def process_user_upload(self, image_path):
        """Complete three-stage processing workflow"""
        
        if not Path(image_path).exists():
            print(f"❌ Image not found: {image_path}")
            return None
        
        # Create session directory
        session_id = int(time.time())
        session_dir = self.output_dir / f"session_{session_id}"
        session_dir.mkdir(exist_ok=True)
        
        original_name = Path(image_path).stem
        
        print(f"\n🎯 Processing user upload: {image_path}")
        print(f"📁 Session directory: {session_dir}")
        
        results = {
            "session_id": session_id,
            "original_image": str(image_path),
            "session_dir": str(session_dir),
            "outputs": {}
        }
        
        # Stage 1: Enhanced Original
        print(f"\n🖼️  STAGE 1: Enhanced Original")
        enhanced_path = self.create_enhanced_original(image_path, session_dir, original_name)
        if enhanced_path:
            results["outputs"]["enhanced_original"] = str(enhanced_path)
            print(f"✅ Enhanced original: {enhanced_path}")
        else:
            print("❌ Enhanced original failed")
        
        # Stage 2: Matching Skeleton
        print(f"\n💀 STAGE 2: Matching Realistic Skeleton")
        skeleton_path = self.create_matching_skeleton(image_path, session_dir, original_name)
        if skeleton_path:
            results["outputs"]["matching_skeleton"] = str(skeleton_path)
            print(f"✅ Matching skeleton: {skeleton_path}")
        else:
            print("❌ Matching skeleton failed")
        
        # Stage 3: Half-and-Half Composite
        print(f"\n🎭 STAGE 3: Half Face, Half Skeleton Composite")
        if enhanced_path and skeleton_path:
            composite_path = self.create_half_composite(enhanced_path, skeleton_path, session_dir, original_name)
            if composite_path:
                results["outputs"]["half_composite"] = str(composite_path)
                print(f"✅ Half composite: {composite_path}")
            else:
                print("❌ Half composite failed")
        else:
            print("⚠️  Skipping composite - missing enhanced or skeleton")
        
        # Generate session metadata
        self.generate_session_metadata(results, session_dir)
        
        print(f"\n🎉 Campaign workflow complete!")
        print(f"📊 Generated {len(results['outputs'])} outputs")
        print(f"📁 All files in: {session_dir}")
        
        return results
    
    def create_enhanced_original(self, image_path, session_dir, original_name):
        """Stage 1: Create enhanced original with background removal"""
        
        try:
            print("🔍 Detecting and enhancing face...")
            
            # Load original image
            img = Image.open(image_path)
            
            # Convert to RGB if needed
            if img.mode != 'RGB':
                img = img.convert('RGB')
            
            # Enhance image quality
            enhancer = ImageEnhance.Sharpness(img)
            img = enhancer.enhance(1.2)  # Slight sharpening
            
            enhancer = ImageEnhance.Color(img)
            img = enhancer.enhance(1.1)  # Slight color enhancement
            
            # Remove background if rembg is available
            if CV2_AVAILABLE:
                print("🎨 Removing background...")
                img_array = np.array(img)
                no_bg = remove(img_array)
                img_no_bg = Image.fromarray(no_bg)
                
                # Create clean background
                clean_bg = Image.new('RGB', img.size, (245, 245, 245))
                clean_bg.paste(img_no_bg, mask=img_no_bg.split()[-1] if img_no_bg.mode == 'RGBA' else None)
                img = clean_bg
            
            # Save enhanced original
            enhanced_path = session_dir / f"{original_name}_enhanced_original.png"
            img.save(enhanced_path, "PNG", optimize=True)
            
            print(f"✅ Enhanced original saved: {enhanced_path}")
            return enhanced_path
            
        except Exception as e:
            print(f"❌ Enhanced original error: {e}")
            return None
    
    def create_matching_skeleton(self, image_path, session_dir, original_name):
        """Stage 2: Create realistic skeleton matching the face"""
        
        if not REPLICATE_AVAILABLE or not self.api_token:
            print("⚠️  Replicate not available - using template skeleton")
            return self.create_template_skeleton(session_dir, original_name)
        
        try:
            print("🤖 Generating matching skeleton with AI...")
            
            # AI prompt for realistic skeleton matching the face
            skeleton_prompt = """
            realistic human skull and skeleton anatomy, front-facing view,
            medical illustration quality, clean white background,
            anatomically accurate bone structure, educational medical visualization,
            scientific precision, high detail, professional medical imaging,
            transparent bone rendering, clinical documentation style
            """
            
            negative_prompt = """
            horror, scary, gore, disturbing, dark background, shadows,
            fantasy elements, cartoon style, unrealistic proportions,
            low quality, blurry, artistic interpretation
            """
            
            with open(image_path, "rb") as image_file:
                output = replicate.run(
                    "stability-ai/stable-diffusion:db21e45d3f7023abc2a46ee38a23973f6dce16bb082a930b0c49861f96d1e5bf",
                    input={
                        "image": image_file,
                        "prompt": skeleton_prompt,
                        "negative_prompt": negative_prompt,
                        "num_inference_steps": 30,
                        "guidance_scale": 8.0,
                        "strength": 0.8,  # High strength for skeleton transformation
                        "width": 512,
                        "height": 512
                    }
                )
            
            if output:
                result_url = output[0] if isinstance(output, list) else output
                
                # Download skeleton result
                import requests
                response = requests.get(result_url)
                
                if response.status_code == 200:
                    skeleton_path = session_dir / f"{original_name}_matching_skeleton.png"
                    with open(skeleton_path, 'wb') as f:
                        f.write(response.content)
                    
                    print(f"✅ AI skeleton generated: {skeleton_path}")
                    return skeleton_path
                else:
                    print(f"❌ Download failed: HTTP {response.status_code}")
                    return self.create_template_skeleton(session_dir, original_name)
            else:
                print("❌ No AI skeleton output")
                return self.create_template_skeleton(session_dir, original_name)
                
        except Exception as e:
            print(f"❌ AI skeleton error: {e}")
            return self.create_template_skeleton(session_dir, original_name)
    
    def create_template_skeleton(self, session_dir, original_name):
        """Fallback: Create template skeleton when AI is not available"""
        
        try:
            print("🎨 Creating template skeleton...")
            
            # Create a simple but professional skeleton template
            skeleton_img = Image.new('RGB', (512, 512), (245, 245, 245))
            draw = ImageDraw.Draw(skeleton_img)
            
            # Draw skull outline
            center = (256, 200)
            skull_radius = 80
            
            # Skull shape
            draw.ellipse([center[0]-skull_radius, center[1]-skull_radius,
                         center[0]+skull_radius, center[1]+skull_radius],
                        outline=(200, 200, 200), width=3, fill=(240, 240, 240))
            
            # Eye sockets
            draw.ellipse([center[0]-40, center[1]-20, center[0]-15, center[1]+5],
                        fill=(220, 220, 220), outline=(180, 180, 180))
            draw.ellipse([center[0]+15, center[1]-20, center[0]+40, center[1]+5],
                        fill=(220, 220, 220), outline=(180, 180, 180))
            
            # Nasal cavity
            draw.polygon([(center[0], center[1]-5), (center[0]-10, center[1]+20),
                         (center[0]+10, center[1]+20)], 
                        fill=(220, 220, 220), outline=(180, 180, 180))
            
            # Jaw
            draw.arc([center[0]-60, center[1]+30, center[0]+60, center[1]+80],
                    start=0, end=180, fill=(200, 200, 200), width=3)
            
            # Spine
            spine_x = center[0]
            for i in range(5):
                y = center[1] + 100 + (i * 20)
                draw.ellipse([spine_x-8, y-4, spine_x+8, y+4],
                           fill=(210, 210, 210), outline=(180, 180, 180))
            
            skeleton_path = session_dir / f"{original_name}_template_skeleton.png"
            skeleton_img.save(skeleton_path, "PNG")
            
            print(f"✅ Template skeleton created: {skeleton_path}")
            return skeleton_path
            
        except Exception as e:
            print(f"❌ Template skeleton error: {e}")
            return None
    
    def create_half_composite(self, enhanced_path, skeleton_path, session_dir, original_name):
        """Stage 3: Create half face, half skeleton composite"""
        
        try:
            print("🎭 Creating half-and-half composite...")
            
            # Load images
            face_img = Image.open(enhanced_path)
            skeleton_img = Image.open(skeleton_path)
            
            # Ensure same size
            target_size = (512, 512)
            face_img = face_img.resize(target_size, Image.Resampling.LANCZOS)
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Convert to RGBA for blending
            face_img = face_img.convert('RGBA')
            skeleton_img = skeleton_img.convert('RGBA')
            
            # Create composite image
            composite = Image.new('RGBA', target_size, (245, 245, 245, 255))
            
            # Left half: Face
            face_left = face_img.crop((0, 0, target_size[0]//2, target_size[1]))
            composite.paste(face_left, (0, 0))
            
            # Right half: Skeleton
            skeleton_right = skeleton_img.crop((target_size[0]//2, 0, target_size[0], target_size[1]))
            composite.paste(skeleton_right, (target_size[0]//2, 0))
            
            # Add subtle blending at the center line
            mask = Image.new('L', target_size, 255)
            mask_draw = ImageDraw.Draw(mask)
            
            # Create gradient at center line
            center_x = target_size[0] // 2
            gradient_width = 20
            
            for i in range(gradient_width):
                alpha = int(255 * (i / gradient_width))
                x = center_x - gradient_width//2 + i
                if 0 <= x < target_size[0]:
                    mask_draw.line([(x, 0), (x, target_size[1])], fill=alpha)
            
            # Apply subtle gradient blend
            blended = Image.composite(face_img, skeleton_img, mask)
            
            # Take center portion for smooth transition
            transition_zone = blended.crop((center_x-10, 0, center_x+10, target_size[1]))
            composite.paste(transition_zone, (center_x-10, 0))
            
            # Add campaign branding
            composite_with_branding = self.add_campaign_branding(composite)
            
            # Save composite
            composite_path = session_dir / f"{original_name}_half_composite.png"
            composite_with_branding.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ Half composite created: {composite_path}")
            return composite_path
            
        except Exception as e:
            print(f"❌ Half composite error: {e}")
            return None
    
    def add_campaign_branding(self, img):
        """Add campaign branding to image"""
        
        try:
            # Create overlay for branding
            overlay = Image.new('RGBA', img.size, (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)
            
            width, height = img.size
            font_size = max(12, min(width, height) // 30)
            margin = font_size * 2
            
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", int(font_size * 1.2))
            except:
                font = ImageFont.load_default()
                title_font = ImageFont.load_default()
            
            # Bottom branding
            message_pos = (width - margin, height - margin * 3)
            draw.text(message_pos, self.campaign_message, anchor="rb",
                     fill=(255, 255, 255, 200), font=font)
            
            cta_pos = (width - margin, height - margin * 2)
            draw.text(cta_pos, self.call_to_action, anchor="rb",
                     fill=(255, 255, 255, 180), font=title_font)
            
            # Combine with original
            if img.mode != 'RGBA':
                img = img.convert('RGBA')
            
            branded = Image.alpha_composite(img, overlay)
            return branded
            
        except Exception as e:
            print(f"❌ Branding error: {e}")
            return img
    
    def generate_session_metadata(self, results, session_dir):
        """Generate comprehensive session metadata"""
        
        metadata = {
            "campaign": {
                "name": "Beneath the Surface",
                "message": self.campaign_message,
                "call_to_action": self.call_to_action,
                "partner": {
                    "name": self.partner_org,
                    "website": self.partner_url
                }
            },
            "session": {
                "session_id": results["session_id"],
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "original_image": results["original_image"],
                "outputs_generated": len(results["outputs"])
            },
            "workflow": {
                "stage_1": "Enhanced original with background removal",
                "stage_2": "Matching realistic skeleton generation",
                "stage_3": "Half face, half skeleton composite",
                "ai_enabled": REPLICATE_AVAILABLE and bool(self.api_token),
                "cv2_enabled": CV2_AVAILABLE
            },
            "outputs": results["outputs"],
            "quality": {
                "resolution": "512x512 optimized",
                "background_removal": "Professional AI-powered",
                "skeleton_generation": "AI-powered realistic" if REPLICATE_AVAILABLE else "Template-based",
                "composite_method": "Half-and-half with gradient blending"
            }
        }
        
        metadata_path = session_dir / "session_metadata.json"
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"📄 Session metadata: {metadata_path}")
    
    def create_gallery_summary(self, session_dir):
        """Create a visual gallery of all three outputs"""
        
        try:
            print("📸 Creating gallery summary...")
            
            # Find output images
            output_files = list(session_dir.glob("*_enhanced_original.png"))
            output_files.extend(list(session_dir.glob("*_skeleton.png")))
            output_files.extend(list(session_dir.glob("*_half_composite.png")))
            
            if len(output_files) < 2:
                return
            
            # Load images
            images = []
            labels = []
            for path in output_files:
                if path.exists():
                    img = Image.open(path)
                    img = img.resize((300, 300), Image.Resampling.LANCZOS)
                    images.append(img)
                    
                    if "enhanced_original" in path.name:
                        labels.append("Enhanced Original")
                    elif "skeleton" in path.name:
                        labels.append("Matching Skeleton")
                    elif "half_composite" in path.name:
                        labels.append("Half Composite")
                    else:
                        labels.append(path.stem)
            
            if not images:
                return
            
            # Create gallery
            gallery_width = len(images) * 300 + (len(images) - 1) * 20 + 40  # 20px spacing, 40px margins
            gallery_height = 400  # 300 for image + 100 for title and labels
            
            gallery = Image.new('RGB', (gallery_width, gallery_height), (245, 245, 245))
            draw = ImageDraw.Draw(gallery)
            
            # Title
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
            
            title = "BENEATH THE SURFACE - THREE-STAGE OUTPUT"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (gallery_width - title_width) // 2
            draw.text((title_x, 20), title, fill=(60, 60, 60), font=title_font)
            
            # Place images with labels
            x_offset = 20
            for i, (img, label) in enumerate(zip(images, labels)):
                # Place image
                gallery.paste(img, (x_offset, 60))
                
                # Add label
                label_bbox = draw.textbbox((0, 0), label, font=label_font)
                label_width = label_bbox[2] - label_bbox[0]
                label_x = x_offset + (300 - label_width) // 2
                draw.text((label_x, 370), label, fill=(80, 80, 80), font=label_font)
                
                x_offset += 320  # 300 image + 20 spacing
            
            gallery_path = session_dir / "campaign_gallery.png"
            gallery.save(gallery_path, "PNG")
            
            print(f"✅ Gallery created: {gallery_path}")
            return gallery_path
            
        except Exception as e:
            print(f"❌ Gallery creation error: {e}")
            return None

def main():
    """Main function for three-stage campaign workflow"""
    
    if len(sys.argv) < 2:
        print("📋 Usage: python campaign_workflow.py faces/Image.jpeg")
        print("\n🎭 This creates three outputs:")
        print("1. Enhanced original (background removed, improved)")
        print("2. Matching realistic skeleton")
        print("3. Half face, half skeleton composite")
        return
    
    image_path = sys.argv[1]
    
    # Initialize workflow
    workflow = CampaignWorkflow()
    
    # Process user upload
    results = workflow.process_user_upload(image_path)
    
    if results and results["outputs"]:
        # Create gallery summary
        session_dir = Path(results["session_dir"])
        workflow.create_gallery_summary(session_dir)
        
        print(f"\n🌟 Campaign outputs ready!")
        print(f"📁 Session: {session_dir}")
        print(f"💫 '{workflow.campaign_message}'")
        print(f"📢 {workflow.call_to_action}")
    else:
        print("\n❌ Campaign workflow failed")

if __name__ == "__main__":
    main()
