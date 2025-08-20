#!/usr/bin/env python3
"""
🦴 Enhanced Face + Skeleton Compositor
Complete workflow: Remini-style enhancement → Skeleton overlay → Final composite
Perfect for "Beneath the Surface" campaign
"""

import os
import sys
import time
import json
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance

class EnhancedFaceSkeletonCompositor:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_faces_dir = Path("remini_style_enhancement")
        self.output_dir = Path("../outputs/archives/\1")
        self.output_dir.mkdir(exist_ok=True)
        
        # Available enhanced faces from previous step
        self.enhanced_faces = {
            "traditional": "traditional_enhanced_1755640204.png",
            "minimal_ai": "minimal_ai_enhanced_1755640222.png",
            "real_esrgan": "real_esrgan_enhanced_1755640253.png", 
            "gfpgan": "gfpgan_enhanced_1755640277.png"
        }
        
        # Skeleton generation prompts optimized for each enhancement type
        self.skeleton_prompts = {
            "medical_accurate": {
                "prompt": "medical skull anatomy, transparent bone structure, anatomical accuracy, scientific illustration, clean white bones, medical visualization, front facing skull, detailed cranium structure",
                "strength": 0.35,
                "specialty": "Medical accuracy for educational campaign"
            },
            "artistic_clean": {
                "prompt": "clean skull illustration, artistic bone structure, minimalist anatomical design, white bones on transparent background, professional medical art, scientific accuracy",
                "strength": 0.30,
                "specialty": "Clean artistic style for professional campaign"
            },
            "futuristic_skeleton": {
                "prompt": "futuristic skull anatomy, high-tech bone visualization, advanced medical imaging style, clean digital bones, professional scientific illustration, modern anatomical art",
                "strength": 0.32,
                "specialty": "Futuristic style matching AI-enhanced faces"
            }
        }
        
        self.negative_prompt = "horror, scary, gore, disturbing, dark, shadows, evil, death, creepy, halloween, zombie, ghost"
    
    def generate_matching_skeleton(self, enhanced_face_path, skeleton_style="medical_accurate"):
        """Generate skeleton that matches the enhanced face"""
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        skeleton_config = self.skeleton_prompts[skeleton_style]
        
        print(f"🦴 GENERATING MATCHING SKELETON")
        print(f"🎯 Style: {skeleton_style}")
        print(f"🔬 Specialty: {skeleton_config['specialty']}")
        print(f"⚡ Strength: {skeleton_config['strength']}")
        print(f"📸 Based on: {enhanced_face_path.name}")
        print()
        
        try:
            with open(enhanced_face_path, "rb") as image_file:
                print("🚀 Generating skeleton...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": skeleton_config["prompt"],
                        "negative_prompt": self.negative_prompt,
                        "strength": skeleton_config["strength"],
                        "num_inference_steps": 30,
                        "guidance_scale": 7.5,
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Skeleton generation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        face_name = enhanced_face_path.stem
                        skeleton_filename = f"skeleton_{skeleton_style}_{face_name}_{timestamp}.png"
                        skeleton_path = self.output_dir / skeleton_filename
                        
                        with open(skeleton_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Skeleton saved: {skeleton_path}")
                        return skeleton_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No skeleton output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Skeleton generation error: {e}")
            return None
    
    def create_half_face_half_skeleton(self, enhanced_face_path, skeleton_path):
        """Create perfect half-face + half-skeleton composite"""
        
        print(f"🎨 CREATING HALF-FACE + HALF-SKELETON COMPOSITE")
        print(f"🎯 Enhanced face: {enhanced_face_path.name}")
        print(f"🦴 Skeleton: {skeleton_path.name}")
        print()
        
        try:
            # Load images
            face_img = Image.open(enhanced_face_path).convert("RGBA")
            skeleton_img = Image.open(skeleton_path).convert("RGBA")
            
            # Ensure same size
            target_size = (1024, 1024)
            face_img = face_img.resize(target_size, Image.Resampling.LANCZOS)
            skeleton_img = skeleton_img.resize(target_size, Image.Resampling.LANCZOS)
            
            print("🚀 Creating composite...")
            
            # Create half-and-half composite
            composite = Image.new("RGBA", target_size, (255, 255, 255, 0))
            
            # Left half: Enhanced face
            left_half = face_img.crop((0, 0, target_size[0] // 2, target_size[1]))
            composite.paste(left_half, (0, 0))
            
            # Right half: Skeleton
            right_half = skeleton_img.crop((target_size[0] // 2, 0, target_size[0], target_size[1]))
            composite.paste(right_half, (target_size[0] // 2, 0))
            
            # Add subtle blending at the center line
            blend_width = 10
            center_x = target_size[0] // 2
            
            # Create gradient mask for smooth transition
            for x in range(max(0, center_x - blend_width), min(target_size[0], center_x + blend_width)):
                alpha = abs(x - center_x) / blend_width
                for y in range(target_size[1]):
                    if x < center_x:
                        # Face side - fade to skeleton
                        face_pixel = face_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(f * alpha + s * (1 - alpha)) for f, s in zip(face_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
                    else:
                        # Skeleton side - fade to face
                        face_pixel = face_img.getpixel((x, y))
                        skeleton_pixel = skeleton_img.getpixel((x, y))
                        blended = tuple(int(s * alpha + f * (1 - alpha)) for f, s in zip(face_pixel[:3], skeleton_pixel[:3]))
                        composite.putpixel((x, y), blended + (255,))
            
            # Save composite
            timestamp = int(time.time())
            face_name = enhanced_face_path.stem
            skeleton_name = skeleton_path.stem
            composite_filename = f"campaign_composite_{face_name}_{skeleton_name}_{timestamp}.png"
            composite_path = self.output_dir / composite_filename
            
            # Convert to RGB for final save
            final_composite = Image.new("RGB", target_size, (255, 255, 255))
            final_composite.paste(composite, mask=composite)
            final_composite.save(composite_path, "PNG", optimize=True)
            
            print(f"✅ Composite created successfully!")
            print(f"📁 Campaign image saved: {composite_path}")
            
            return composite_path
            
        except Exception as e:
            print(f"❌ Composite creation error: {e}")
            return None
    
    def create_campaign_set(self, face_type="gfpgan", skeleton_style="medical_accurate"):
        """Create complete campaign set: enhanced face + skeleton + composite"""
        
        print(f"🎭" + "="*70 + "🎭")
        print(f"🎊        CREATING COMPLETE CAMPAIGN SET               🎊")
        print(f"🎯        Enhanced Face + Skeleton + Composite         🎯")
        print(f"🔬        Perfect for 'Beneath the Surface' Campaign   🔬")
        print(f"🎭" + "="*70 + "🎭")
        print()
        
        # Get enhanced face path
        if face_type not in self.enhanced_faces:
            print(f"❌ Face type '{face_type}' not found")
            print(f"Available types: {list(self.enhanced_faces.keys())}")
            return None
        
        enhanced_face_filename = self.enhanced_faces[face_type]
        enhanced_face_path = self.enhanced_faces_dir / enhanced_face_filename
        
        if not enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {enhanced_face_path}")
            return None
        
        print(f"🖼️  Using enhanced face: {face_type}")
        print(f"🦴 Skeleton style: {skeleton_style}")
        print()
        
        # Step 1: Generate matching skeleton
        print("STEP 1: Generate Matching Skeleton")
        print("-" * 40)
        skeleton_path = self.generate_matching_skeleton(enhanced_face_path, skeleton_style)
        if not skeleton_path:
            print("❌ Skeleton generation failed")
            return None
        
        print()
        
        # Step 2: Create composite
        print("STEP 2: Create Half-Face + Half-Skeleton Composite")
        print("-" * 50)
        composite_path = self.create_half_face_half_skeleton(enhanced_face_path, skeleton_path)
        if not composite_path:
            print("❌ Composite creation failed")
            return None
        
        print()
        
        # Step 3: Create campaign summary
        print("STEP 3: Create Campaign Summary")
        print("-" * 35)
        summary_path = self.create_campaign_summary(enhanced_face_path, skeleton_path, composite_path, face_type, skeleton_style)
        
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊           CAMPAIGN SET COMPLETE!                    🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        print(f"\n✅ Campaign files created:")
        print(f"  🖼️  Enhanced face: {enhanced_face_path.name}")
        print(f"  🦴 Matching skeleton: {skeleton_path.name}")
        print(f"  🎨 Final composite: {composite_path.name}")
        if summary_path:
            print(f"  📊 Campaign summary: {summary_path.name}")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        
        print(f"\n🚀 CAMPAIGN READY!")
        print("🎯 Your 'Beneath the Surface' image is ready for:")
        print("  • Web gallery display")
        print("  • Social media sharing") 
        print("  • Anti-racism campaign use")
        print("  • Community participation")
        
        return {
            "enhanced_face": enhanced_face_path,
            "skeleton": skeleton_path,
            "composite": composite_path,
            "summary": summary_path
        }
    
    def create_campaign_summary(self, face_path, skeleton_path, composite_path, face_type, skeleton_style):
        """Create visual summary of the campaign creation process"""
        
        try:
            # Load images
            face_img = Image.open(face_path)
            skeleton_img = Image.open(skeleton_path)
            composite_img = Image.open(composite_path)
            
            # Create summary layout
            img_size = (300, 300)
            margin = 30
            arrow_width = 60
            
            summary_width = img_size[0] * 3 + arrow_width * 2 + margin * 4
            summary_height = img_size[1] + 200
            
            summary = Image.new('RGB', (summary_width, summary_height), (248, 248, 248))
            draw = ImageDraw.Draw(summary)
            
            # Resize images
            face_resized = face_img.resize(img_size, Image.Resampling.LANCZOS)
            skeleton_resized = skeleton_img.resize(img_size, Image.Resampling.LANCZOS)
            composite_resized = composite_img.resize(img_size, Image.Resampling.LANCZOS)
            
            # Place images
            x1 = margin
            x2 = x1 + img_size[0] + arrow_width + margin
            x3 = x2 + img_size[0] + arrow_width + margin
            y = 80
            
            summary.paste(face_resized, (x1, y))
            summary.paste(skeleton_resized, (x2, y))
            summary.paste(composite_resized, (x3, y))
            
            # Fonts
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
                info_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
                info_font = ImageFont.load_default()
            
            # Title
            title = "BENEATH THE SURFACE - CAMPAIGN CREATION PROCESS"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (summary_width - title_width) // 2
            draw.text((title_x, 20), title, fill=(40, 40, 40), font=title_font)
            
            # Subtitle
            subtitle = '"Different faces, same foundation" | Anti-racism through visual equality'
            subtitle_bbox = draw.textbbox((0, 0), subtitle, font=info_font)
            subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
            subtitle_x = (summary_width - subtitle_width) // 2
            draw.text((subtitle_x, 50), subtitle, fill=(80, 80, 80), font=info_font)
            
            # Arrows
            arrow_y = y + img_size[1] // 2
            
            # Arrow 1
            arrow1_start = x1 + img_size[0] + 10
            arrow1_end = x2 - 10
            draw.line([(arrow1_start, arrow_y), (arrow1_end, arrow_y)], fill=(100, 100, 100), width=3)
            draw.polygon([(arrow1_end - 10, arrow_y - 5), (arrow1_end, arrow_y), (arrow1_end - 10, arrow_y + 5)], fill=(100, 100, 100))
            
            # Arrow 2
            arrow2_start = x2 + img_size[0] + 10
            arrow2_end = x3 - 10
            draw.line([(arrow2_start, arrow_y), (arrow2_end, arrow_y)], fill=(100, 100, 100), width=3)
            draw.polygon([(arrow2_end - 10, arrow_y - 5), (arrow2_end, arrow_y), (arrow2_end - 10, arrow_y + 5)], fill=(100, 100, 100))
            
            # Labels
            label_y = y + img_size[1] + 20
            
            # Step 1
            step1_x = x1 + img_size[0] // 2
            draw.text((step1_x, label_y), "STEP 1", anchor="mt", fill=(60, 60, 60), font=label_font)
            draw.text((step1_x, label_y + 20), "Enhanced Face", anchor="mt", fill=(80, 80, 80), font=info_font)
            draw.text((step1_x, label_y + 35), f"Method: {face_type.replace('_', ' ').title()}", anchor="mt", fill=(120, 120, 120), font=info_font)
            
            # Step 2
            step2_x = x2 + img_size[0] // 2
            draw.text((step2_x, label_y), "STEP 2", anchor="mt", fill=(60, 60, 60), font=label_font)
            draw.text((step2_x, label_y + 20), "Matching Skeleton", anchor="mt", fill=(80, 80, 80), font=info_font)
            draw.text((step2_x, label_y + 35), f"Style: {skeleton_style.replace('_', ' ').title()}", anchor="mt", fill=(120, 120, 120), font=info_font)
            
            # Step 3
            step3_x = x3 + img_size[0] // 2
            draw.text((step3_x, label_y), "STEP 3", anchor="mt", fill=(60, 60, 60), font=label_font)
            draw.text((step3_x, label_y + 20), "Campaign Composite", anchor="mt", fill=(80, 80, 80), font=info_font)
            draw.text((step3_x, label_y + 35), "Half Face + Half Skeleton", anchor="mt", fill=(120, 120, 120), font=info_font)
            
            # Campaign info
            campaign_info = [
                "✅ Ready for: Web gallery, social sharing, community participation",
                "🎯 Message: Demonstrates shared human anatomy beneath surface differences",
                "🤝 Purpose: Anti-racism education and community building through visual equality"
            ]
            
            for i, info in enumerate(campaign_info):
                info_bbox = draw.textbbox((0, 0), info, font=info_font)
                info_width = info_bbox[2] - info_bbox[0]
                info_x = (summary_width - info_width) // 2
                draw.text((info_x, label_y + 70 + i * 18), info, fill=(80, 80, 80), font=info_font)
            
            # Save summary
            timestamp = int(time.time())
            summary_filename = f"campaign_summary_{face_type}_{skeleton_style}_{timestamp}.png"
            summary_path = self.output_dir / summary_filename
            summary.save(summary_path, "PNG")
            
            print(f"📊 Campaign summary created: {summary_path}")
            return summary_path
            
        except Exception as e:
            print(f"⚠️  Campaign summary creation failed: {e}")
            return None

def main():
    """Main function"""
    
    compositor = EnhancedFaceSkeletonCompositor()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete campaign set with default settings
            face_type = sys.argv[2] if len(sys.argv) > 2 else "gfpgan"
            skeleton_style = sys.argv[3] if len(sys.argv) > 3 else "medical_accurate"
            compositor.create_campaign_set(face_type, skeleton_style)
        elif command == "list":
            # List available options
            print("🎨 Available Enhanced Faces:")
            for key, filename in compositor.enhanced_faces.items():
                print(f"  • {key}: {filename}")
            print()
            print("🦴 Available Skeleton Styles:")
            for key, config in compositor.skeleton_prompts.items():
                print(f"  • {key}: {config['specialty']}")
        else:
            print("❌ Unknown command")
    else:
        print("🎭 Enhanced Face + Skeleton Compositor")
        print("🎯 Complete 'Beneath the Surface' Campaign Creation")
        print()
        print("Commands:")
        print("  python face_skeleton_compositor.py create [face_type] [skeleton_style]")
        print("  python face_skeleton_compositor.py list")
        print()
        print("Examples:")
        print("  python face_skeleton_compositor.py create gfpgan medical_accurate")
        print("  python face_skeleton_compositor.py create traditional futuristic_skeleton")
        print("  python face_skeleton_compositor.py create minimal_ai artistic_clean")
        print()
        print("🎯 Creates: Enhanced face + Matching skeleton + Final composite")

if __name__ == "__main__":
    main()
