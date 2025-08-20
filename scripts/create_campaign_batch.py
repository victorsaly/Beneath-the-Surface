#!/usr/bin/env python3
"""
🚀 Campaign Batch Generator
Create multiple campaign variations with your face
"""

import subprocess
import time
from pathlib import Path

def create_campaign_batch():
    """Generate campaign variations while waiting for Replicate"""
    
    print("🚀 CAMPAIGN BATCH GENERATION")
    print("=" * 50)
    print("Creating multiple variations with your face...")
    
    face_image = "../assets/faces/Image.jpeg"
    if not Path(face_image).exists():
        print(f"❌ Face image not found: {face_image}")
        return
    
    # Different skeleton styles
    skeletons = [
        ("classic", "../outputs/quality_tests/test_images/skeleton/classic_skeleton.png"),
        ("artistic", "../outputs/quality_tests/test_images/skeleton/artistic_skeleton.png"), 
        ("bold", "../outputs/quality_tests/test_images/skeleton/bold_skeleton.png")
    ]
    
    results = []
    
    for style_name, skeleton_path in skeletons:
        if not Path(skeleton_path).exists():
            print(f"⚠️  Skeleton not found: {skeleton_path}")
            continue
            
        print(f"\n🎨 Creating {style_name} campaign variation...")
        
        try:
            # Run enhanced compositor
            result = subprocess.run([
                "python", "../enhanced-photo-compositor.py",
                face_image, skeleton_path
            ], capture_output=True, text=True)
            
            if result.returncode == 0:
                print(f"✅ {style_name} variation created successfully!")
                
                # Find the output file
                output_dir = Path("../outputs/quality_tests/test_images/output")
                campaign_files = list(output_dir.glob("Image_enhanced_campaign*"))
                if campaign_files:
                    latest_file = max(campaign_files, key=lambda p: p.stat().st_mtime)
                    new_name = output_dir / f"campaign_{style_name}_variation.png"
                    
                    # Copy to campaign-specific name
                    import shutil
                    shutil.copy2(latest_file, new_name)
                    results.append(new_name)
                    print(f"📁 Saved as: {new_name}")
                
            else:
                print(f"❌ Failed to create {style_name} variation")
                print(f"Error: {result.stderr}")
                
        except Exception as e:
            print(f"❌ Error creating {style_name}: {e}")
        
        time.sleep(1)  # Brief pause between generations
    
    print(f"\n🎉 Campaign batch complete!")
    print(f"📊 Generated {len(results)} campaign variations")
    
    if results:
        print("\n📁 Campaign files created:")
        for result_file in results:
            print(f"   • {result_file}")
        
        # Create campaign gallery
        create_campaign_gallery(results)
    
    print("\n🌟 Your anti-racism campaign is ready!")
    print("💫 'Different faces, same foundation'")

def create_campaign_gallery(image_paths):
    """Create a gallery showing all campaign variations"""
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        
        if len(image_paths) < 2:
            return
        
        print("\n📸 Creating campaign gallery...")
        
        # Load images
        images = []
        for path in image_paths:
            if Path(path).exists():
                img = Image.open(path)
                # Resize to consistent size
                img = img.resize((400, 400), Image.Resampling.LANCZOS)
                images.append(img)
        
        if not images:
            return
        
        # Create gallery layout
        cols = min(3, len(images))
        rows = (len(images) + cols - 1) // cols
        
        gallery_width = cols * 400 + (cols - 1) * 20  # 20px spacing
        gallery_height = rows * 400 + (rows - 1) * 20 + 100  # 100px for title
        
        gallery = Image.new('RGB', (gallery_width, gallery_height), (245, 245, 245))
        draw = ImageDraw.Draw(gallery)
        
        # Add title
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
        except:
            title_font = ImageFont.load_default()
        
        title = "BENEATH THE SURFACE - CAMPAIGN VARIATIONS"
        title_bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = title_bbox[2] - title_bbox[0]
        title_x = (gallery_width - title_width) // 2
        
        draw.text((title_x, 20), title, fill=(60, 60, 60), font=title_font)
        
        # Place images
        y_offset = 80
        for i, img in enumerate(images):
            row = i // cols
            col = i % cols
            
            x = col * (400 + 20)
            y = y_offset + row * (400 + 20)
            
            gallery.paste(img, (x, y))
        
        # Save gallery
        gallery_path = Path("../outputs/quality_tests/test_images/output/campaign_gallery.png")
        gallery.save(gallery_path, "PNG")
        
        print(f"✅ Campaign gallery created: {gallery_path}")
        
    except Exception as e:
        print(f"❌ Gallery creation error: {e}")

if __name__ == "__main__":
    create_campaign_batch()
