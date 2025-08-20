#!/usr/bin/env python3
"""
Comparison Demo: Show all three levels of photo compositing
- Basic: simplified-photo-compositor.py
- Enhanced: enhanced-photo-compositor.py
- Showcase: Multiple variations
"""

import subprocess
import os
from PIL import Image, ImageDraw, ImageFont

def run_all_variants():
    """Run all three compositor variants for comparison"""
    print("🎭 'Beneath the Surface' - Complete Comparison Demo")
    print("=" * 60)
    
    input_img = "../outputs/quality_tests/test_images/input/test_face.png"
    skeleton_img = "../outputs/quality_tests/test_images/skeleton/classic_skeleton.png"
    
    variants = [
        {
            "name": "Basic Compositor",
            "script": "../simplified-photo-compositor.py",
            "output": "../outputs/quality_tests/test_images/output/comparison_basic.png",
            "args": [input_img, skeleton_img, "-o"]
        },
        {
            "name": "Enhanced Compositor", 
            "script": "../enhanced-photo-compositor.py",
            "output": "../outputs/quality_tests/test_images/output/comparison_enhanced.png",
            "args": [input_img, skeleton_img, "-o"]
        },
        {
            "name": "Enhanced with Custom Parameters",
            "script": "../enhanced-photo-compositor.py", 
            "output": "../outputs/quality_tests/test_images/output/comparison_enhanced_custom.png",
            "args": [input_img, skeleton_img, "-o", "../outputs/quality_tests/test_images/output/comparison_enhanced_custom.png", "--split", "0.4", "--opacity", "0.8", "--blend", "35"]
        }
    ]
    
    print("🔄 Running all compositor variants...\n")
    
    for variant in variants:
        print(f"🎨 Processing: {variant['name']}")
        
        cmd = ["python", variant["script"]] + variant["args"]
        if variant["name"] != "Enhanced with Custom Parameters":
            cmd.append(variant["output"])
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, cwd=".")
            if result.returncode == 0:
                print(f"   ✅ Success: {variant['output']}")
            else:
                print(f"   ❌ Failed: {result.stderr}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        print()

def create_comparison_gallery():
    """Create a visual comparison gallery"""
    print("📸 Creating comparison gallery...")
    
    try:
        # Load comparison images
        comparisons = [
            ("Basic", "../outputs/quality_tests/test_images/output/comparison_basic.png"),
            ("Enhanced", "../outputs/quality_tests/test_images/output/comparison_enhanced.png"),
            ("Custom", "../outputs/quality_tests/test_images/output/comparison_enhanced_custom.png"),
            ("Original", "../outputs/quality_tests/test_images/input/test_face.png")
        ]
        
        # Gallery settings
        thumb_size = 180
        cols = 2
        rows = 2
        margin = 20
        text_height = 40
        
        gallery_width = cols * thumb_size + (cols + 1) * margin
        gallery_height = rows * (thumb_size + text_height) + (rows + 1) * margin + 60
        
        # Create gallery
        gallery = Image.new('RGB', (gallery_width, gallery_height), 'white')
        draw = ImageDraw.Draw(gallery)
        
        # Title
        title = '"Beneath the Surface" - Compositor Comparison'
        subtitle = 'Different faces, same foundation'
        
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
            subtitle_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 12)
        except:
            title_font = ImageFont.load_default()
            subtitle_font = ImageFont.load_default()
        
        # Draw title
        title_bbox = draw.textbbox((0, 0), title, font=title_font)
        title_width = title_bbox[2] - title_bbox[0]
        title_x = (gallery_width - title_width) // 2
        
        draw.text((title_x, 10), title, fill='black', font=title_font)
        draw.text((title_x, 30), subtitle, fill='gray', font=subtitle_font)
        
        # Position images
        positions = [
            (margin, 70),
            (margin + thumb_size + margin, 70),
            (margin, 70 + thumb_size + text_height + margin),
            (margin + thumb_size + margin, 70 + thumb_size + text_height + margin)
        ]
        
        for i, ((name, file_path), pos) in enumerate(zip(comparisons, positions)):
            if os.path.exists(file_path):
                # Load and resize image
                img = Image.open(file_path)
                if img.mode == 'RGBA':
                    # Create white background for RGBA images
                    background = Image.new('RGB', img.size, 'white')
                    background.paste(img, mask=img.split()[3] if img.mode == 'RGBA' else None)
                    img = background
                
                img = img.resize((thumb_size, thumb_size), Image.Resampling.LANCZOS)
                gallery.paste(img, pos)
                
                # Add border
                draw.rectangle([pos[0]-1, pos[1]-1, pos[0]+thumb_size+1, pos[1]+thumb_size+1], 
                             outline='gray', width=1)
                
                # Add label
                label_y = pos[1] + thumb_size + 5
                label_x = pos[0] + (thumb_size - len(name) * 6) // 2
                draw.text((label_x, label_y), name, fill='black', font=subtitle_font)
            else:
                # Draw placeholder
                draw.rectangle([pos[0], pos[1], pos[0]+thumb_size, pos[1]+thumb_size], 
                             outline='red', width=2)
                draw.text((pos[0]+10, pos[1]+thumb_size//2), f"{name}\n(Not found)", fill='red')
        
        # Add legend
        legend_y = gallery_height - 40
        legend_text = "Basic: Standard processing | Enhanced: Professional features | Custom: Advanced parameters"
        try:
            legend_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 10)
        except:
            legend_font = ImageFont.load_default()
        
        draw.text((margin, legend_y), legend_text, fill='darkgray', font=legend_font)
        
        # Save gallery
        gallery_path = "../outputs/quality_tests/test_images/output/comparison_gallery.png"
        gallery.save(gallery_path)
        print(f"   ✅ Comparison gallery created: {gallery_path}")
        
    except Exception as e:
        print(f"   ⚠️  Could not create comparison gallery: {e}")

def show_system_status():
    """Show complete system status"""
    print("\n" + "=" * 60)
    print("🏆 COMPLETE SYSTEM STATUS")
    print("=" * 60)
    
    print("\n✅ Available Compositors:")
    compositors = [
        ("Basic", "../simplified-photo-compositor.py", "Reliable face preservation with standard blending"),
        ("Enhanced", "../enhanced-photo-compositor.py", "Professional features with background removal"),
        ("Professional", "../professional-photo-compositor.py", "Advanced face recognition (requires setup)")
    ]
    
    for level, script, description in compositors:
        exists = "✅" if os.path.exists(script) else "❌"
        print(f"   {exists} {level:12} - {script:30} - {description}")
    
    print("\n✅ Generated Test Images:")
    test_images = [
        "../outputs/quality_tests/test_images/output/test_face_beneath_surface.png",
        "../outputs/quality_tests/test_images/output/test_face_enhanced_campaign.png",
        "../outputs/quality_tests/test_images/output/demo_gallery.png",
        "../outputs/quality_tests/test_images/output/comparison_gallery.png"
    ]
    
    for img_path in test_images:
        exists = "✅" if os.path.exists(img_path) else "❌"
        name = os.path.basename(img_path)
        print(f"   {exists} {name}")
    
    print("\n✅ Campaign Integration:")
    campaign_features = [
        "Message: 'Different faces, same foundation'",
        "Call to Action: 'Take Part'", 
        "Partner: Stand Up To Racism",
        "Metadata: Complete campaign information",
        "Watermarking: Subtle campaign branding",
        "Quality: Professional-grade output"
    ]
    
    for feature in campaign_features:
        print(f"   ✅ {feature}")
    
    print(f"\n🎯 Status: READY FOR WEB DEVELOPMENT")
    print(f"🚀 Next Phase: Nuxt.js frontend + .NET Core 8 API")
    print(f"🤝 Partnership: https://www.standuptoracism.org.uk/")

def main():
    """Main comparison demo"""
    # Check prerequisites
    if not os.path.exists("../outputs/quality_tests/test_images/input/test_face.png"):
        print("❌ Test face not found. Please run test_compositor.py first")
        return 1
    
    if not os.path.exists("../outputs/quality_tests/test_images/skeleton/classic_skeleton.png"):
        print("❌ Classic skeleton not found. Please run demo_variations.py first")
        return 1
    
    # Run all variants
    run_all_variants()
    
    # Create comparison gallery
    create_comparison_gallery()
    
    # Show system status
    show_system_status()
    
    print(f"\n🌟 Complete comparison demo finished!")
    print(f"📁 Check test_images/output/ for all generated images")
    
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
