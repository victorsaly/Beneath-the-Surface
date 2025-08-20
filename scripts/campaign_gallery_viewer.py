#!/usr/bin/env python3
"""
🖼️ Campaign Gallery Viewer
View all skull and face combinations created
"""

import os
import sys
from pathlib import Path
try:
    from PIL import Image, ImageDraw, ImageFont
    import webbrowser
    import tempfile
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "pillow"])
    from PIL import Image, ImageDraw, ImageFont
    import webbrowser
    import tempfile

class CampaignGalleryViewer:
    def __init__(self):
        self.base_dir = Path("/Users/victorsaly/Documents/StormDev/FaceCampaign")
        self.output_dir = Path("campaign_gallery_viewer")
        self.output_dir.mkdir(exist_ok=True)
    
    def find_all_campaign_images(self):
        """Find all campaign images in the workspace"""
        
        print("🔍 SEARCHING FOR ALL CAMPAIGN IMAGES")
        print("📁 Scanning workspace for skull+face combinations...")
        print()
        
        campaign_images = []
        
        # Define campaign directories to search
        campaign_dirs = [
            "campaign_output",
            "futuristic_campaign_output", 
            "shutterstock_results",
            "background_removed_campaign",
            "anatomical_alignment_campaign",
            "seamless_blending_campaign",
            "professional_overlay_campaign",
            "reference_style_transfer_campaign",
            "precise_prompt_integration",
            "symmetrical_skull_integration",
            "manual_symmetry_enforcement"
        ]
        
        for dir_name in campaign_dirs:
            dir_path = self.base_dir / dir_name
            if dir_path.exists():
                print(f"📂 Scanning {dir_name}/...")
                
                # Look for campaign images
                for image_path in dir_path.glob("**/*.png"):
                    # Skip certain files
                    skip_patterns = [
                        "prepared_", "enhanced_", "bg_removed_", "session_metadata",
                        "raw_", "demo", "test"
                    ]
                    
                    if not any(pattern in image_path.name.lower() for pattern in skip_patterns):
                        if any(keyword in image_path.name.lower() for keyword in [
                            "campaign", "composite", "skull", "half", "symmetr", "blend"
                        ]):
                            campaign_images.append({
                                "path": image_path,
                                "name": image_path.name,
                                "directory": dir_name,
                                "size": image_path.stat().st_size
                            })
                            print(f"   ✅ Found: {image_path.name}")
        
        print(f"\n🎯 Total campaign images found: {len(campaign_images)}")
        return campaign_images
    
    def create_gallery_grid(self, campaign_images, images_per_row=3):
        """Create a visual gallery grid of all campaigns"""
        
        print("\n🖼️ CREATING VISUAL GALLERY GRID")
        print(f"📐 Layout: {images_per_row} images per row")
        print("🎨 Processing: Thumbnails + Labels + Grid layout")
        print()
        
        if not campaign_images:
            print("❌ No campaign images to display")
            return None
        
        # Sort by creation time (newest first)
        campaign_images.sort(key=lambda x: x['path'].stat().st_mtime, reverse=True)
        
        # Calculate grid dimensions
        num_images = len(campaign_images)
        num_rows = (num_images + images_per_row - 1) // images_per_row
        
        # Thumbnail settings
        thumb_size = (300, 300)
        label_height = 60
        padding = 20
        
        # Calculate total gallery size
        gallery_width = (thumb_size[0] + padding) * images_per_row + padding
        gallery_height = (thumb_size[1] + label_height + padding) * num_rows + padding
        
        # Create gallery background
        gallery = Image.new("RGB", (gallery_width, gallery_height), (20, 20, 20))
        
        print(f"📊 Gallery dimensions: {gallery_width}x{gallery_height}")
        print(f"🔢 Grid: {num_rows} rows × {images_per_row} columns")
        print()
        
        # Process each image
        for i, img_info in enumerate(campaign_images):
            try:
                print(f"🖼️ Processing {i+1}/{num_images}: {img_info['name']}")
                
                # Calculate position
                row = i // images_per_row
                col = i % images_per_row
                
                x = col * (thumb_size[0] + padding) + padding
                y = row * (thumb_size[1] + label_height + padding) + padding
                
                # Load and resize image
                img = Image.open(img_info['path']).convert("RGB")
                img_thumb = img.resize(thumb_size, Image.Resampling.LANCZOS)
                
                # Paste thumbnail
                gallery.paste(img_thumb, (x, y))
                
                # Add label
                draw = ImageDraw.Draw(gallery)
                
                # Create label text
                label_text = f"{img_info['directory']}"
                filename_text = img_info['name'][:30] + ("..." if len(img_info['name']) > 30 else "")
                
                # Label background
                label_y = y + thumb_size[1]
                draw.rectangle([x, label_y, x + thumb_size[0], label_y + label_height], 
                             fill=(40, 40, 40))
                
                # Label text (use default font)
                try:
                    draw.text((x + 10, label_y + 5), label_text, fill=(255, 255, 255))
                    draw.text((x + 10, label_y + 25), filename_text, fill=(200, 200, 200))
                except:
                    # Fallback if font issues
                    draw.text((x + 10, label_y + 20), f"{i+1}. {label_text}", fill=(255, 255, 255))
                
            except Exception as e:
                print(f"❌ Error processing {img_info['name']}: {e}")
                continue
        
        # Save gallery
        import time
        timestamp = int(time.time())
        gallery_path = self.output_dir / f"CAMPAIGN_GALLERY_{timestamp}.png"
        gallery.save(gallery_path, "PNG", optimize=True)
        
        print(f"\n✅ Gallery created: {gallery_path}")
        return gallery_path
    
    def create_html_viewer(self, campaign_images):
        """Create an HTML viewer for all campaigns"""
        
        print("\n🌐 CREATING HTML GALLERY VIEWER")
        print("📄 Generating interactive HTML page...")
        
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Campaign Gallery - Skull & Face Combinations</title>
            <style>
                body {
                    background: #1a1a1a;
                    color: #ffffff;
                    font-family: Arial, sans-serif;
                    margin: 20px;
                }
                .header {
                    text-align: center;
                    margin-bottom: 30px;
                }
                .gallery {
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
                    gap: 20px;
                    max-width: 1200px;
                    margin: 0 auto;
                }
                .campaign-item {
                    background: #2a2a2a;
                    border-radius: 10px;
                    padding: 15px;
                    box-shadow: 0 4px 8px rgba(0,0,0,0.3);
                }
                .campaign-image {
                    width: 100%;
                    height: 300px;
                    object-fit: cover;
                    border-radius: 8px;
                    cursor: pointer;
                    transition: transform 0.3s;
                }
                .campaign-image:hover {
                    transform: scale(1.05);
                }
                .campaign-info {
                    margin-top: 10px;
                }
                .campaign-title {
                    font-size: 16px;
                    font-weight: bold;
                    color: #4CAF50;
                    margin-bottom: 5px;
                }
                .campaign-details {
                    font-size: 12px;
                    color: #cccccc;
                }
                .modal {
                    display: none;
                    position: fixed;
                    z-index: 1000;
                    left: 0;
                    top: 0;
                    width: 100%;
                    height: 100%;
                    background-color: rgba(0,0,0,0.9);
                }
                .modal-content {
                    margin: auto;
                    display: block;
                    width: 90%;
                    max-width: 800px;
                    max-height: 90%;
                    object-fit: contain;
                }
                .close {
                    position: absolute;
                    top: 15px;
                    right: 35px;
                    color: #f1f1f1;
                    font-size: 40px;
                    font-weight: bold;
                    cursor: pointer;
                }
            </style>
        </head>
        <body>
            <div class="header">
                <h1>🎯 Campaign Gallery - Skull & Face Combinations</h1>
                <p>Click any image to view full size</p>
            </div>
            
            <div class="gallery">
        """
        
        # Add each campaign image
        for img_info in campaign_images:
            # Convert absolute path to relative for HTML
            rel_path = os.path.relpath(img_info['path'], self.output_dir)
            
            html_content += f"""
                <div class="campaign-item">
                    <img src="{rel_path}" alt="{img_info['name']}" class="campaign-image" onclick="openModal('{rel_path}')">
                    <div class="campaign-info">
                        <div class="campaign-title">{img_info['directory']}</div>
                        <div class="campaign-details">{img_info['name']}</div>
                    </div>
                </div>
            """
        
        html_content += """
            </div>
            
            <!-- Modal for full-size images -->
            <div id="myModal" class="modal">
                <span class="close" onclick="closeModal()">&times;</span>
                <img class="modal-content" id="modalImg">
            </div>
            
            <script>
                function openModal(src) {
                    document.getElementById('myModal').style.display = 'block';
                    document.getElementById('modalImg').src = src;
                }
                
                function closeModal() {
                    document.getElementById('myModal').style.display = 'none';
                }
                
                // Close modal when clicking outside image
                window.onclick = function(event) {
                    var modal = document.getElementById('myModal');
                    if (event.target == modal) {
                        closeModal();
                    }
                }
            </script>
        </body>
        </html>
        """
        
        # Save HTML file
        html_path = self.output_dir / "campaign_gallery.html"
        with open(html_path, 'w') as f:
            f.write(html_content)
        
        print(f"✅ HTML gallery created: {html_path}")
        return html_path
    
    def view_all_campaigns(self):
        """Main function to view all skull+face campaigns"""
        
        print("🎯" + "="*70 + "🎯")
        print("🖼️       CAMPAIGN GALLERY VIEWER                      🖼️")
        print("💀       View All Skull & Face Combinations           💀")
        print("🎯" + "="*70 + "🎯")
        print()
        
        # Find all campaign images
        campaign_images = self.find_all_campaign_images()
        
        if not campaign_images:
            print("❌ No campaign images found!")
            print("🔧 Make sure you've run the campaign creation scripts first")
            return None
        
        # Create visual gallery grid
        gallery_path = self.create_gallery_grid(campaign_images)
        
        # Create HTML viewer
        html_path = self.create_html_viewer(campaign_images)
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊     CAMPAIGN GALLERY VIEWER COMPLETE!              🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        print(f"\n📊 GALLERY SUMMARY:")
        print(f"✅ Total campaigns found: {len(campaign_images)}")
        print(f"📁 Gallery files location: {self.output_dir}/")
        print()
        
        print(f"🖼️ VIEWING OPTIONS:")
        print(f"1. 📄 Visual Grid: {gallery_path}")
        print(f"2. 🌐 Interactive HTML: {html_path}")
        print()
        
        print("📂 CAMPAIGN DIRECTORIES SCANNED:")
        dirs_found = set(img['directory'] for img in campaign_images)
        for i, dir_name in enumerate(sorted(dirs_found), 1):
            count = sum(1 for img in campaign_images if img['directory'] == dir_name)
            print(f"   {i}. {dir_name}: {count} images")
        
        print(f"\n🚀 NEXT STEPS:")
        print(f"• Open the HTML file in your browser for interactive viewing")
        print(f"• Or check the visual grid image for a quick overview")
        print(f"• All original high-resolution files are in their respective directories")
        
        # Try to open HTML in browser
        try:
            print(f"\n🌐 Opening HTML gallery in browser...")
            webbrowser.open(f'file://{html_path.absolute()}')
            print("✅ HTML gallery opened in browser!")
        except Exception as e:
            print(f"⚠️ Could not auto-open browser: {e}")
            print(f"🔧 Manually open: {html_path}")
        
        return {
            "total_campaigns": len(campaign_images),
            "gallery_grid": gallery_path,
            "html_viewer": html_path,
            "campaign_images": campaign_images
        }

def main():
    """Main function"""
    
    import time
    
    viewer = CampaignGalleryViewer()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "view":
            # View all campaigns
            viewer.view_all_campaigns()
        elif command == "list":
            # Just list campaigns
            campaign_images = viewer.find_all_campaign_images()
            print(f"\n📋 CAMPAIGN LIST:")
            for i, img in enumerate(campaign_images, 1):
                print(f"   {i}. {img['directory']}/{img['name']}")
        else:
            print("❌ Unknown command")
    else:
        print("🖼️ Campaign Gallery Viewer")
        print("💀 View all skull & face combinations")
        print()
        print("Commands:")
        print("  python campaign_gallery_viewer.py view  # View all campaigns")
        print("  python campaign_gallery_viewer.py list  # List all campaigns")
        print()
        print("🎯 Goal: See all your skull+face campaign results")

if __name__ == "__main__":
    main()
