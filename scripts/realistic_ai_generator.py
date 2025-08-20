#!/usr/bin/env python3
"""
🧠 Realistic AI Skull Overlay Generator
Uses Replicate API for professional img2img transformation
Creates medical visualization style transparent skull effects

Features:
- Preserves original face structure
- Adds realistic anatomical overlay  
- Professional medical imaging quality
- Anti-racism campaign integration
"""

import os
import sys
import requests
import json
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import time

# Check for replicate package
try:
    import replicate
except ImportError:
    print("❌ Replicate package not found")
    print("🔧 Installing: pip install replicate")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate"])
    import replicate

class RealisticSkullGenerator:
    def __init__(self, api_token=None):
        """Initialize with Replicate API token"""
        self.api_token = api_token or os.getenv('REPLICATE_API_TOKEN')
        if not self.api_token:
            print("⚠️  No Replicate API token found")
            print("🔑 Get token at: https://replicate.com/account/api-tokens")
            print("📝 Set with: export REPLICATE_API_TOKEN='your-token'")
        
        # Campaign settings
        self.campaign_message = "Different faces, same foundation"
        self.call_to_action = "Take Part"
        self.partner_org = "Stand Up To Racism"
        self.partner_url = "https://www.standuptoracism.org.uk/"
        
        # Create output directory
        self.output_dir = Path("../outputs/archives/\1")
        self.output_dir.mkdir(exist_ok=True)
    
    def get_anatomical_prompts(self):
        """Professional anatomical visualization prompts"""
        return {
            "medical_visualization": {
                "positive": """
                professional medical visualization, transparent human skull and brain anatomy overlay,
                realistic face preservation, ghosted anatomical structure visible through translucent skin,
                medical imaging style, scientific illustration, high detail, photorealistic,
                front facing portrait, clean background, clinical lighting, radiology scan aesthetic,
                precise anatomical accuracy, educational medical content
                """,
                "negative": """
                cartoon, anime, low quality, blurry, distorted face, horror, gore, scary, 
                unrealistic proportions, fantasy, supernatural, dark lighting, shadows
                """,
                "strength": 0.35  # Preserves face well
            },
            
            "anatomical_art": {
                "positive": """
                artistic medical illustration, elegant anatomical transparency, sophisticated skull overlay,
                preserved facial features, ghosted bone structure, scientific beauty, 
                museum quality medical art, anatomical drawing style, precise detail,
                educational visualization, clean aesthetic, professional presentation
                """,
                "negative": """
                horror, scary, gore, disturbing, low quality, cartoonish, unrealistic,
                distorted anatomy, dark mood, supernatural elements
                """,
                "strength": 0.4  # Slightly more artistic
            },
            
            "clinical_precision": {
                "positive": """
                clinical medical imaging, precise anatomical overlay, diagnostic quality visualization,
                realistic face with transparent skull, medical scan aesthetic, hospital grade imaging,
                scientific accuracy, educational medical content, clean clinical presentation,
                radiological transparency, precise bone structure detail
                """,
                "negative": """
                artistic interpretation, stylized, cartoon, unrealistic, horror elements,
                dark lighting, dramatic effects, low quality, blurred details
                """,
                "strength": 0.3  # Maximum face preservation
            }
        }
    
    def generate_realistic_skull_overlay(self, image_path, style="medical_visualization"):
        """Generate realistic skull overlay using Replicate AI"""
        
        if not self.api_token:
            print("❌ Cannot generate without API token")
            return None
        
        print(f"🧠 Generating realistic skull overlay for: {image_path}")
        print(f"🎨 Style: {style}")
        
        # Get prompt configuration
        prompts = self.get_anatomical_prompts()
        if style not in prompts:
            style = "medical_visualization"
        
        config = prompts[style]
        
        try:
            # High-quality img2img model
            model = "stability-ai/stable-diffusion:27b93a2413e7f36cd83da926f365628db72731618c63089a82e503cde0b01e85"
            
            print("🚀 Submitting to Replicate API...")
            
            with open(image_path, "rb") as image_file:
                output = replicate.run(
                    model,
                    input={
                        "image": image_file,
                        "prompt": config["positive"],
                        "negative_prompt": config["negative"],
                        "num_inference_steps": 50,
                        "guidance_scale": 7.5,
                        "strength": config["strength"],
                        "scheduler": "K_EULER_ANCESTRAL",
                        "width": 768,
                        "height": 768
                    }
                )
            
            if output:
                print("✅ AI generation successful!")
                return output[0] if isinstance(output, list) else output
            else:
                print("❌ No output received")
                return None
                
        except Exception as e:
            print(f"❌ Replicate API error: {e}")
            return None
    
    def download_and_process_result(self, image_url, original_path, style):
        """Download AI result and add campaign branding"""
        
        try:
            print("📥 Downloading AI-generated image...")
            response = requests.get(image_url)
            
            if response.status_code == 200:
                # Save original AI result
                original_name = Path(original_path).stem
                ai_result_path = self.output_dir / f"{original_name}_{style}_ai_raw.png"
                
                with open(ai_result_path, 'wb') as f:
                    f.write(response.content)
                
                print(f"✅ AI result saved: {ai_result_path}")
                
                # Add campaign branding
                branded_path = self.add_campaign_branding(ai_result_path, original_name, style)
                
                return branded_path
                
            else:
                print(f"❌ Download failed: {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Download error: {e}")
            return None
    
    def add_campaign_branding(self, ai_image_path, original_name, style):
        """Add anti-racism campaign branding to AI result"""
        
        try:
            # Load AI result
            img = Image.open(ai_image_path)
            width, height = img.size
            
            # Create overlay for branding
            overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)
            
            # Campaign watermark (subtle)
            watermark_size = min(width, height) // 20
            watermark_pos = (width - watermark_size * 12, height - watermark_size * 3)
            
            try:
                # Try to use a clean font
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", watermark_size)
            except:
                font = ImageFont.load_default()
            
            # Draw campaign message
            draw.text(watermark_pos, self.campaign_message, 
                     fill=(255, 255, 255, 180), font=font)
            
            # Draw call to action
            cta_pos = (watermark_pos[0], watermark_pos[1] + watermark_size + 5)
            draw.text(cta_pos, self.call_to_action, 
                     fill=(255, 255, 255, 160), font=font)
            
            # Combine with original
            branded = Image.alpha_composite(img.convert('RGBA'), overlay)
            
            # Save final campaign image
            campaign_path = self.output_dir / f"{original_name}_{style}_campaign.png"
            branded.save(campaign_path, "PNG")
            
            print(f"✅ Campaign image created: {campaign_path}")
            
            # Generate metadata
            self.generate_metadata(campaign_path, original_name, style, ai_image_path)
            
            return campaign_path
            
        except Exception as e:
            print(f"❌ Branding error: {e}")
            return ai_image_path
    
    def generate_metadata(self, final_path, original_name, style, ai_path):
        """Generate campaign metadata"""
        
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
            "processing": {
                "method": "AI-Powered Realistic Transformation",
                "api": "Replicate Stable Diffusion",
                "style": style,
                "original_image": str(original_name),
                "ai_raw": str(ai_path),
                "final_output": str(final_path),
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            },
            "quality": {
                "face_preservation": "High - AI img2img with low strength",
                "anatomical_accuracy": "Professional medical visualization",
                "resolution": "768x768 optimized",
                "style_quality": "Photorealistic"
            }
        }
        
        metadata_path = final_path.with_suffix('.json')
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"📄 Metadata saved: {metadata_path}")
    
    def batch_process_faces(self, image_paths, styles=None):
        """Process multiple faces with different styles"""
        
        if not styles:
            styles = ["medical_visualization", "anatomical_art", "clinical_precision"]
        
        results = []
        total = len(image_paths) * len(styles)
        current = 0
        
        print(f"🔄 Batch processing {len(image_paths)} images with {len(styles)} styles")
        print(f"📊 Total generations: {total}")
        
        for image_path in image_paths:
            if not Path(image_path).exists():
                print(f"⚠️  Skipping missing file: {image_path}")
                continue
                
            for style in styles:
                current += 1
                print(f"\n📊 Progress: {current}/{total}")
                
                # Generate AI result
                ai_url = self.generate_realistic_skull_overlay(image_path, style)
                
                if ai_url:
                    # Download and brand
                    final_path = self.download_and_process_result(ai_url, image_path, style)
                    if final_path:
                        results.append(final_path)
                        print(f"✅ Completed: {final_path}")
                else:
                    print(f"❌ Failed generation for {image_path} with {style}")
                
                # Rate limiting
                time.sleep(2)
        
        print(f"\n🎯 Batch complete! Generated {len(results)} campaign images")
        return results
    
    def create_demo_without_api(self):
        """Create demo showing what results would look like"""
        
        print("🎭 Creating demo of realistic AI skull overlay...")
        print("💡 This shows the concept - real results require Replicate API token")
        
        # Create demo image
        demo_img = Image.new('RGB', (768, 768), (240, 240, 240))
        draw = ImageDraw.Draw(demo_img)
        
        # Draw demo face outline
        face_center = (384, 300)
        face_radius = 150
        draw.ellipse([face_center[0]-face_radius, face_center[1]-face_radius,
                     face_center[0]+face_radius, face_center[1]+face_radius], 
                    fill=(220, 200, 180), outline=(200, 180, 160), width=3)
        
        # Draw demo skull overlay (simplified)
        skull_color = (255, 255, 255, 100)  # Semi-transparent white
        draw.ellipse([face_center[0]-face_radius+20, face_center[1]-face_radius+20,
                     face_center[0]+face_radius-20, face_center[1]+face_radius-20], 
                    outline=(200, 200, 200), width=2)
        
        # Add eyes
        eye_y = face_center[1] - 30
        draw.ellipse([face_center[0]-50, eye_y-15, face_center[0]-20, eye_y+15], 
                    fill=(100, 100, 100))
        draw.ellipse([face_center[0]+20, eye_y-15, face_center[0]+50, eye_y+15], 
                    fill=(100, 100, 100))
        
        # Add demo text
        try:
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 30)
            title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 40)
        except:
            font = ImageFont.load_default()
            title_font = ImageFont.load_default()
        
        # Title
        draw.text((384, 100), "REALISTIC AI SKULL OVERLAY", anchor="mm", 
                 fill=(60, 60, 60), font=title_font)
        
        # Campaign message
        draw.text((384, 500), self.campaign_message, anchor="mm", 
                 fill=(80, 80, 80), font=font)
        
        # Demo note
        draw.text((384, 600), "Real API generates photorealistic medical visualization", 
                 anchor="mm", fill=(120, 120, 120), font=font)
        
        # Call to action
        draw.text((384, 650), self.call_to_action, anchor="mm", 
                 fill=(200, 50, 50), font=font)
        
        # Partner
        draw.text((384, 700), f"Supporting: {self.partner_org}", anchor="mm", 
                 fill=(100, 100, 100), font=font)
        
        # Save demo
        demo_path = self.output_dir / "demo_realistic_ai_concept.png"
        demo_img.save(demo_path, "PNG")
        
        print(f"🎨 Demo concept saved: {demo_path}")
        print("\n🚀 Ready for real generation with Replicate API!")
        
        return demo_path

def main():
    """Main function for realistic AI skull overlay generation"""
    
    generator = RealisticSkullGenerator()
    
    print("🧠" + "="*60 + "🧠")
    print("🌟     REALISTIC AI SKULL OVERLAY GENERATOR       🌟")
    print("🤖     Professional Medical Visualization        🤖")
    print("💫     'Different faces, same foundation'        💫")
    print("🧠" + "="*60 + "🧠")
    print()
    
    # Check for API token
    if not generator.api_token:
        print("🎭 Creating demo concept (no API token)")
        demo_path = generator.create_demo_without_api()
        print(f"\n📋 To generate real images:")
        print("1. Get Replicate API token: https://replicate.com/account/api-tokens")
        print("2. Set: export REPLICATE_API_TOKEN='your-token'")
        print("3. Run: python realistic_ai_generator.py your_photo.jpg")
        return
    
    # Check for input image
    if len(sys.argv) < 2:
        print("📸 Usage: python realistic_ai_generator.py image.jpg [style]")
        print("\n🎨 Available styles:")
        prompts = generator.get_anatomical_prompts()
        for style_name, config in prompts.items():
            print(f"   • {style_name} (strength: {config['strength']})")
        print("\n🚀 Example: python realistic_ai_generator.py photo.jpg medical_visualization")
        return
    
    image_path = sys.argv[1]
    style = sys.argv[2] if len(sys.argv) > 2 else "medical_visualization"
    
    if not Path(image_path).exists():
        print(f"❌ Image not found: {image_path}")
        return
    
    # Generate realistic skull overlay
    print(f"🎯 Processing: {image_path}")
    ai_url = generator.generate_realistic_skull_overlay(image_path, style)
    
    if ai_url:
        final_path = generator.download_and_process_result(ai_url, image_path, style)
        if final_path:
            print(f"\n🎉 SUCCESS! Campaign image ready: {final_path}")
            print(f"📁 Check {generator.output_dir}/ for all files")
            print("\n🌟 Ready for anti-racism campaign launch!")
        else:
            print("❌ Processing failed")
    else:
        print("❌ AI generation failed")

if __name__ == "__main__":
    main()
