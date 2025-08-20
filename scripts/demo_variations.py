#!/usr/bin/env python3
"""
Demo script showing different composition styles for the campaign
Generates multiple variations to showcase the system's flexibility
"""

import os
import subprocess
import sys
from PIL import Image, ImageDraw

def create_demo_variations():
    """Create different skeleton overlays for demo purposes"""
    print("🎨 Creating demo skeleton variations...")
    
    # Create different skeleton styles
    styles = {
        "classic": {"color": "white", "width": 3, "style": "medical"},
        "artistic": {"color": "lightgray", "width": 2, "style": "sketch"},
        "bold": {"color": "white", "width": 4, "style": "strong"}
    }
    
    for style_name, params in styles.items():
        create_skeleton_style(style_name, params)

def create_skeleton_style(name, params):
    """Create a skeleton overlay with specific style parameters"""
    img = Image.new('RGBA', (512, 512), color=(0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    color = params["color"]
    width = params["width"]
    
    # Draw skull based on style
    if params["style"] == "medical":
        # Precise medical illustration style
        draw.ellipse([128, 100, 384, 300], fill=None, outline=color, width=width)
        draw.ellipse([160, 160, 210, 210], fill=None, outline=color, width=width-1)
        draw.ellipse([302, 160, 352, 210], fill=None, outline=color, width=width-1)
        draw.polygon([(256, 200), (236, 260), (276, 260)], fill=None, outline=color, width=width-1)
        draw.arc([158, 260, 354, 350], start=0, end=180, fill=None, width=width)
        
    elif params["style"] == "sketch":
        # Artistic sketch style
        draw.ellipse([130, 102, 382, 298], fill=None, outline=color, width=width)
        draw.ellipse([162, 162, 208, 208], fill=None, outline=color, width=width)
        draw.ellipse([304, 162, 350, 208], fill=None, outline=color, width=width)
        draw.polygon([(254, 205), (240, 255), (270, 255)], fill=None, outline=color, width=width)
        
    elif params["style"] == "strong":
        # Bold, high-contrast style
        draw.ellipse([125, 98, 387, 302], fill=None, outline=color, width=width)
        draw.ellipse([158, 158, 212, 212], fill=None, outline=color, width=width)
        draw.ellipse([300, 158, 354, 212], fill=None, outline=color, width=width)
        draw.polygon([(256, 198), (234, 262), (278, 262)], fill=None, outline=color, width=width)
        draw.arc([155, 258, 357, 352], start=0, end=180, fill=None, width=width)
    
    # Add some anatomical details
    if params["style"] != "sketch":
        # Cheekbones
        draw.arc([140, 220, 200, 260], start=0, end=90, fill=None, width=width-1)
        draw.arc([312, 220, 372, 260], start=90, end=180, fill=None, width=width-1)
    
    # Save the skeleton
    skeleton_path = f"../outputs/quality_tests/test_images/skeleton/{name}_skeleton.png"
    img.save(skeleton_path)
    print(f"   ✅ Created {name} skeleton: {skeleton_path}")

def run_demo_compositions():
    """Run the compositor with different parameters to show variations"""
    print("\n🎭 Running demo compositions...")
    
    base_cmd = ["python", "../simplified-photo-compositor.py", "../outputs/quality_tests/test_images/input/test_face.png"]
    
    demos = [
        {
            "name": "Classic (50/50 split)",
            "skeleton": "../outputs/quality_tests/test_images/skeleton/classic_skeleton.png",
            "args": ["--split", "0.5"],
            "output": "../outputs/quality_tests/test_images/output/demo_classic.png"
        },
        {
            "name": "Artistic (40/60 split)",
            "skeleton": "../outputs/quality_tests/test_images/skeleton/artistic_skeleton.png", 
            "args": ["--split", "0.4", "--opacity", "0.7"],
            "output": "../outputs/quality_tests/test_images/output/demo_artistic.png"
        },
        {
            "name": "Bold (60/40 split)",
            "skeleton": "../outputs/quality_tests/test_images/skeleton/bold_skeleton.png",
            "args": ["--split", "0.6", "--opacity", "0.9", "--blend", "30"],
            "output": "../outputs/quality_tests/test_images/output/demo_bold.png"
        },
        {
            "name": "Subtle blend (wide zone)",
            "skeleton": "../outputs/quality_tests/test_images/skeleton/classic_skeleton.png",
            "args": ["--split", "0.5", "--opacity", "0.6", "--blend", "50"],
            "output": "../outputs/quality_tests/test_images/output/demo_subtle.png"
        }
    ]
    
    for demo in demos:
        print(f"\n🎨 Creating: {demo['name']}")
        cmd = base_cmd + [demo["skeleton"]] + ["-o", demo["output"]] + demo["args"]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            if result.returncode == 0:
                print(f"   ✅ Success: {demo['output']}")
            else:
                print(f"   ❌ Failed: {result.stderr}")
        except Exception as e:
            print(f"   ❌ Error: {e}")

def create_demo_gallery():
    """Create a visual summary of all demo outputs"""
    print("\n📸 Creating demo gallery summary...")
    
    try:
        from PIL import Image, ImageDraw, ImageFont
        
        # Load demo images
        demo_files = [
            ("Classic", "../outputs/quality_tests/test_images/output/demo_classic.png"),
            ("Artistic", "../outputs/quality_tests/test_images/output/demo_artistic.png"), 
            ("Bold", "../outputs/quality_tests/test_images/output/demo_bold.png"),
            ("Subtle", "../outputs/quality_tests/test_images/output/demo_subtle.png")
        ]
        
        # Create gallery layout (2x2)
        thumb_size = 200
        gallery_width = thumb_size * 2 + 60  # padding
        gallery_height = thumb_size * 2 + 120  # padding + text
        
        gallery = Image.new('RGB', (gallery_width, gallery_height), 'white')
        draw = ImageDraw.Draw(gallery)
        
        # Title
        title = '"Beneath the Surface" Demo Gallery'
        draw.text((20, 10), title, fill='black')
        draw.text((20, 30), 'Different faces, same foundation', fill='gray')
        
        # Arrange demo images
        positions = [(20, 60), (240, 60), (20, 280), (240, 280)]
        
        for i, ((name, file_path), pos) in enumerate(zip(demo_files, positions)):
            if os.path.exists(file_path):
                img = Image.open(file_path)
                img = img.resize((thumb_size, thumb_size), Image.Resampling.LANCZOS)
                gallery.paste(img, pos)
                
                # Add label
                label_y = pos[1] + thumb_size + 5
                draw.text((pos[0], label_y), name, fill='black')
        
        # Save gallery
        gallery_path = "../outputs/quality_tests/test_images/output/demo_gallery.png"
        gallery.save(gallery_path)
        print(f"   ✅ Gallery created: {gallery_path}")
        
    except Exception as e:
        print(f"   ⚠️  Could not create gallery: {e}")

def main():
    """Main demo function"""
    print("🎭 'Beneath the Surface' Campaign Demo")
    print("=" * 50)
    print("Showcasing different composition styles and parameters\n")
    
    # Ensure we have the virtual environment
    if not os.path.exists("photo-compositing-env"):
        print("❌ Virtual environment not found. Please run:")
        print("   python3 -m venv photo-compositing-env")
        print("   source photo-compositing-env/bin/activate")
        print("   pip install opencv-python Pillow numpy requests rembg onnxruntime")
        return 1
    
    # Check if test face exists
    if not os.path.exists("../outputs/quality_tests/test_images/input/test_face.png"):
        print("❌ Test face not found. Please run test_compositor.py first:")
        print("   python test_compositor.py")
        return 1
    
    # Create demo variations
    create_demo_variations()
    
    # Run compositions
    run_demo_compositions()
    
    # Create gallery
    create_demo_gallery()
    
    print("\n🌟 Demo completed!")
    print("\nGenerated files:")
    print("   📁 test_images/output/demo_*.png - Individual demo images")
    print("   📸 test_images/output/demo_gallery.png - Visual summary")
    print("   📄 test_images/output/*_metadata.json - Processing metadata")
    
    print(f"\n🎯 Campaign Message: 'Different faces, same foundation'")
    print(f"📢 Call to Action: 'Take Part'")
    print(f"🤝 Partner: Stand Up To Racism")
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
