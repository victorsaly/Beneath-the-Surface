#!/usr/bin/env python3
"""
Demo AI Face Compositor - Simulates AI generation for testing
Creates mock AI faces for demonstration purposes when API key isn't available
"""

import os
import sys
from PIL import Image, ImageDraw, ImageFont
import subprocess

def create_mock_ai_face(profile_name, output_dir="ai_generated_faces"):
    """Create a mock AI-generated face for demo purposes"""
    try:
        os.makedirs(output_dir, exist_ok=True)
        
        # Create a realistic-looking mock portrait
        img_size = (1024, 1024)
        img = Image.new('RGB', img_size, color='lightblue')
        draw = ImageDraw.Draw(img)
        
        # Define profile-specific characteristics
        profile_styles = {
            "diverse_young_professional": {
                "bg_color": "lightgray",
                "skin_tone": "peachpuff",
                "style": "professional"
            },
            "mature_multicultural_leader": {
                "bg_color": "lightsteelblue", 
                "skin_tone": "sandybrown",
                "style": "executive"
            },
            "young_diverse_student": {
                "bg_color": "lightcyan",
                "skin_tone": "wheat", 
                "style": "casual"
            },
            "middle_aged_professional": {
                "bg_color": "lavender",
                "skin_tone": "tan",
                "style": "business"
            },
            "diverse_healthcare_worker": {
                "bg_color": "lightgreen",
                "skin_tone": "lightsalmon",
                "style": "medical"
            },
            "young_diverse_artist": {
                "bg_color": "mistyrose",
                "skin_tone": "navajowhite",
                "style": "creative"
            }
        }
        
        style = profile_styles.get(profile_name, profile_styles["diverse_young_professional"])
        
        # Background
        img = Image.new('RGB', img_size, color=style["bg_color"])
        draw = ImageDraw.Draw(img)
        
        # Face outline (larger, more realistic proportions)
        face_width = 320
        face_height = 400
        face_x = (img_size[0] - face_width) // 2
        face_y = (img_size[1] - face_height) // 2 - 50
        
        # Head/face shape
        draw.ellipse([face_x, face_y, face_x + face_width, face_y + face_height], 
                    fill=style["skin_tone"], outline='black', width=2)
        
        # Eyes (more realistic positioning)
        eye_y = face_y + face_height // 3
        eye_width = 40
        eye_height = 25
        
        # Left eye
        left_eye_x = face_x + face_width // 3 - eye_width // 2
        draw.ellipse([left_eye_x, eye_y, left_eye_x + eye_width, eye_y + eye_height], 
                    fill='white', outline='black', width=2)
        # Left pupil
        pupil_x = left_eye_x + eye_width // 2 - 8
        pupil_y = eye_y + eye_height // 2 - 8
        draw.ellipse([pupil_x, pupil_y, pupil_x + 16, pupil_y + 16], fill='black')
        
        # Right eye
        right_eye_x = face_x + 2 * face_width // 3 - eye_width // 2
        draw.ellipse([right_eye_x, eye_y, right_eye_x + eye_width, eye_y + eye_height], 
                    fill='white', outline='black', width=2)
        # Right pupil
        pupil_x = right_eye_x + eye_width // 2 - 8
        pupil_y = eye_y + eye_height // 2 - 8
        draw.ellipse([pupil_x, pupil_y, pupil_x + 16, pupil_y + 16], fill='black')
        
        # Eyebrows
        brow_y = eye_y - 15
        draw.arc([left_eye_x - 5, brow_y, left_eye_x + eye_width + 5, brow_y + 10], 
                start=0, end=180, fill='black', width=3)
        draw.arc([right_eye_x - 5, brow_y, right_eye_x + eye_width + 5, brow_y + 10], 
                start=0, end=180, fill='black', width=3)
        
        # Nose
        nose_x = face_x + face_width // 2
        nose_y = face_y + face_height // 2 - 20
        nose_points = [(nose_x, nose_y), (nose_x - 15, nose_y + 40), (nose_x + 15, nose_y + 40)]
        draw.polygon(nose_points, fill='rosybrown', outline='black', width=1)
        
        # Mouth
        mouth_y = face_y + 2 * face_height // 3
        mouth_width = 60
        mouth_x = face_x + face_width // 2 - mouth_width // 2
        draw.arc([mouth_x, mouth_y, mouth_x + mouth_width, mouth_y + 30], 
                start=0, end=180, fill='red', width=4)
        
        # Add style-specific details
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
        except:
            font = ImageFont.load_default()
        
        # Profile label
        draw.text((50, 50), f"Mock AI: {profile_name}", fill='black', font=font)
        
        # Style indicator
        style_indicators = {
            "professional": "👔 Professional",
            "executive": "💼 Executive", 
            "casual": "🎓 Student",
            "business": "💻 Business",
            "medical": "🏥 Healthcare",
            "creative": "🎨 Artist"
        }
        
        indicator = style_indicators.get(style["style"], "👤 Person")
        draw.text((50, img_size[1] - 100), indicator, fill='black', font=font)
        
        # Save
        output_path = os.path.join(output_dir, f"{profile_name}_ai_face.png")
        img.save(output_path)
        
        print(f"   ✅ Mock AI face created: {output_path}")
        return output_path
        
    except Exception as e:
        print(f"   ❌ Error creating mock AI face: {e}")
        return None

def demo_ai_campaign_generation():
    """Demonstrate AI campaign generation with mock faces"""
    print("🎭 Demo: AI-Generated Campaign Series")
    print("=" * 60)
    print("🤖 Creating mock AI faces for demonstration...")
    print("(For real AI faces, provide OpenAI API key to ai_face_compositor.py)")
    print()
    
    # Profiles to demo
    demo_profiles = [
        "diverse_young_professional",
        "mature_multicultural_leader", 
        "young_diverse_student"
    ]
    
    generated_campaigns = []
    
    for i, profile in enumerate(demo_profiles, 1):
        print(f"🎨 Creating Demo Campaign {i}/{len(demo_profiles)}: {profile}")
        
        # Create mock AI face
        ai_face_path = create_mock_ai_face(profile)
        if not ai_face_path:
            continue
        
        # Apply compositing to mock face
        skeleton_styles = ["classic", "artistic", "bold"]
        campaign_images = []
        
        for skeleton_style in skeleton_styles:
            skeleton_path = f"../outputs/quality_tests/test_images/skeleton/{skeleton_style}_skeleton.png"
            if not os.path.exists(skeleton_path):
                print(f"   ⚠️  Skeleton not found: {skeleton_path}")
                continue
            
            output_filename = f"{profile}_{skeleton_style}_demo_campaign.png"
            output_path = f"../outputs/quality_tests/test_images/output/{output_filename}"
            
            print(f"   🎨 Compositing with {skeleton_style} skeleton...")
            
            # Use enhanced compositor
            cmd = [
                "python", "../enhanced-photo-compositor.py",
                ai_face_path,
                skeleton_path,
                "-o", output_path
            ]
            
            try:
                result = subprocess.run(cmd, capture_output=True, text=True, cwd=".")
                if result.returncode == 0:
                    campaign_images.append(output_path)
                    print(f"      ✅ Created: {output_path}")
                else:
                    print(f"      ❌ Failed: {result.stderr}")
            except Exception as e:
                print(f"      ❌ Error: {e}")
        
        if campaign_images:
            generated_campaigns.append({
                "profile": profile,
                "ai_face": ai_face_path,
                "campaign_images": campaign_images
            })
            print(f"   ✅ Generated {len(campaign_images)} campaign variations\n")
    
    return generated_campaigns

def create_demo_ai_gallery(generated_campaigns):
    """Create gallery of demo AI campaign images"""
    try:
        if not generated_campaigns:
            return None
        
        print("📸 Creating Demo AI Campaign Gallery...")
        
        # Gallery settings
        thumb_size = 200
        margin = 25
        text_height = 50
        title_height = 100
        
        # Calculate layout
        total_images = sum(len(campaign['campaign_images']) for campaign in generated_campaigns)
        cols = 3
        rows = (total_images + cols - 1) // cols
        
        gallery_width = cols * thumb_size + (cols + 1) * margin
        gallery_height = title_height + rows * (thumb_size + text_height) + (rows + 1) * margin
        
        # Create gallery
        gallery = Image.new('RGB', (gallery_width, gallery_height), 'white')
        draw = ImageDraw.Draw(gallery)
        
        # Fonts
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 20)
            label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 12)
        except:
            title_font = ImageFont.load_default()
            label_font = ImageFont.load_default()
        
        # Title
        title = 'Demo: AI + Skeleton Compositing Campaign'
        subtitle = '"Different faces, same foundation" - Mock AI Demonstration'
        
        title_bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = title_bbox[2] - title_bbox[0]
        title_x = (gallery_width - title_width) // 2
        
        draw.text((title_x, 15), title, fill='black', font=title_font)
        draw.text((title_x, 45), subtitle, fill='gray', font=label_font)
        draw.text((title_x, 65), '🤖 Mock AI Faces → 🎭 Professional Compositing → 🌟 Campaign Ready', 
                 fill='darkblue', font=label_font)
        
        # Place images
        img_idx = 0
        for campaign in generated_campaigns:
            for campaign_img_path in campaign['campaign_images']:
                if os.path.exists(campaign_img_path):
                    row = img_idx // cols
                    col = img_idx % cols
                    
                    x = margin + col * (thumb_size + margin)
                    y = title_height + margin + row * (thumb_size + text_height + margin)
                    
                    # Load and resize
                    img = Image.open(campaign_img_path)
                    if img.mode == 'RGBA':
                        background = Image.new('RGB', img.size, 'white')
                        background.paste(img, mask=img.split()[3])
                        img = background
                    
                    img.thumbnail((thumb_size, thumb_size), Image.Resampling.LANCZOS)
                    
                    # Center
                    centered_x = x + (thumb_size - img.size[0]) // 2
                    centered_y = y + (thumb_size - img.size[1]) // 2
                    
                    gallery.paste(img, (centered_x, centered_y))
                    
                    # Border
                    draw.rectangle([centered_x-1, centered_y-1, 
                                  centered_x+img.size[0]+1, centered_y+img.size[1]+1], 
                                 outline='gray', width=1)
                    
                    # Label
                    parts = os.path.basename(campaign_img_path).split('_')
                    profile_short = parts[0][:8] + parts[1][:8] if len(parts) > 1 else parts[0][:12]
                    style = parts[2] if len(parts) > 2 else "demo"
                    
                    label = f"{profile_short}_{style}"
                    label_y = y + thumb_size + 5
                    label_x = x + (thumb_size - len(label) * 5) // 2
                    draw.text((label_x, label_y), label, fill='black', font=label_font)
                    
                    # Demo indicator
                    draw.text((centered_x + 5, centered_y + 5), "🤖", fill='blue', font=label_font)
                    
                    img_idx += 1
        
        # Footer
        footer_y = gallery_height - 30
        footer_text = "Demo Complete • Ready for Real AI Generation with OpenAI API"
        footer_bbox = draw.textbbox((0, 0), footer_text, font=label_font)
        footer_width = footer_bbox[2] - footer_bbox[0]
        footer_x = (gallery_width - footer_width) // 2
        
        draw.text((footer_x, footer_y), footer_text, fill='darkgreen', font=label_font)
        
        # Save
        gallery_path = "../outputs/quality_tests/test_images/output/demo_ai_campaign_gallery.png"
        gallery.save(gallery_path)
        print(f"   ✅ Demo AI gallery created: {gallery_path}")
        
        return gallery_path
        
    except Exception as e:
        print(f"   ❌ Error creating demo gallery: {e}")
        return None

def main():
    """Main demo function"""
    print("🎭 'Beneath the Surface' - AI + Skeleton Compositing Demo")
    print("Demonstration of AI face generation + professional compositing\n")
    
    # Check prerequisites
    if not os.path.exists("../outputs/quality_tests/test_images/skeleton/classic_skeleton.png"):
        print("❌ Skeleton overlays not found. Please run demo_variations.py first")
        return 1
    
    if not os.path.exists("../enhanced-photo-compositor.py"):
        print("❌ Enhanced compositor not found")
        return 1
    
    # Generate demo campaigns
    campaigns = demo_ai_campaign_generation()
    
    if campaigns:
        # Create gallery
        gallery_path = create_demo_ai_gallery(campaigns)
        
        print(f"\n🌟 Demo AI Campaign Complete!")
        print(f"📊 Generated {len(campaigns)} mock AI profiles")
        print(f"🎨 Created {sum(len(c['campaign_images']) for c in campaigns)} campaign images")
        if gallery_path:
            print(f"📸 Demo Gallery: {gallery_path}")
        
        print(f"\n🚀 Next Steps:")
        print(f"   1. Get OpenAI API key: https://platform.openai.com/api-keys")
        print(f"   2. Set environment: export OPENAI_API_KEY='your-key'")
        print(f"   3. Generate real AI faces: python ai_face_compositor.py --generate 3")
        
        print(f"\n🎯 Campaign: 'Different faces, same foundation'")
        print(f"🤝 Ready for: Real AI generation + Professional compositing!")
        
        return 0
    else:
        print("❌ Demo generation failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
