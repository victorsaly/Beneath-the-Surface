#!/usr/bin/env python3
"""
🧠 Shutterstock-Style Skull Overlay Generator
Professional img2img transformation using Replicate API
Creates high-quality transparent skull effects with face preservation

Usage:
    python shutterstock_generator.py photo.jpg half_skull      # Half face, half skull
    python shutterstock_generator.py photo.jpg anatomical      # Bold anatomical overlay
    python shutterstock_generator.py demo                      # Test without API key
"""

import os
import sys
import requests
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import time
import json

# Check for replicate
try:
    import replicate
    REPLICATE_AVAILABLE = True
except ImportError:
    REPLICATE_AVAILABLE = False
    print("⚠️  Replicate not available - will show demo only")

class ShutterstockStyleGenerator:
    def __init__(self):
        """Initialize with Replicate API token"""
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.output_dir = Path("../outputs/archives/shutterstock_results")
        self.output_dir.mkdir(exist_ok=True)
        
        # Campaign branding
        self.campaign_message = "Different faces, same foundation"
        self.call_to_action = "Take Part"
        
    def get_style_configurations(self):
        """Professional style configurations matching Shutterstock examples"""
        return {
            "half_skull": {
                "name": "Half Face, Half Skull",
                "description": "Professional portrait with half transparent skull anatomy",
                "prompt": """
                professional portrait photography, half human face half transparent skull anatomy,
                realistic facial features perfectly preserved, medical visualization overlay,
                clean studio lighting, ultra high detail, photorealistic quality,
                anatomical accuracy, scientific illustration style,
                transparent bone structure visible through skin,
                front facing portrait, neutral expression, 8K resolution,
                professional headshot quality, clinical precision
                """,
                "negative_prompt": """
                horror, scary, gore, disturbing, low quality, blurry, pixelated,
                cartoon, anime, unrealistic proportions, dark lighting,
                dramatic shadows, fantasy elements, amateur photography,
                distorted face, unnatural colors, artificial effects
                """,
                "strength": 0.25,  # Very low for maximum face preservation
                "guidance_scale": 7.0,
                "steps": 25  # Reduced for memory efficiency
            },
            
            "anatomical": {
                "name": "Bold Anatomical Portrait", 
                "description": "Bold portrait with ghosted anatomical overlay",
                "prompt": """
                bold portrait photography, realistic human face with ghosted skull overlay,
                professional headshot quality, transparent anatomical structure,
                medical imaging aesthetic, scientific visualization excellence,
                clean background, perfect studio lighting, ultra high resolution,
                preserved facial features, anatomical transparency effect,
                educational medical illustration style, premium photography,
                clinical documentation quality, precise anatomical detail
                """,
                "negative_prompt": """
                horror, gore, scary, disturbing, low quality, cartoon,
                unrealistic anatomy, dark mood, supernatural elements,
                blurred details, amateur photography, distorted proportions,
                artificial lighting, harsh shadows, fantasy style
                """,
                "strength": 0.35,  # Balanced artistic effect
                "guidance_scale": 8.0,
                "steps": 25  # Reduced for memory efficiency
            },
            
            "medical_precision": {
                "name": "Medical Precision Overlay",
                "description": "Clinical-grade medical visualization",
                "prompt": """
                clinical medical imaging, precision anatomical overlay,
                diagnostic quality visualization, realistic face with transparent skull,
                medical scan aesthetic, hospital grade imaging quality,
                scientific accuracy, educational medical content,
                clean clinical presentation, radiological transparency,
                precise bone structure detail, professional medical photography,
                anatomical textbook quality, medical education standard
                """,
                "negative_prompt": """
                artistic interpretation, stylized effects, cartoon, unrealistic,
                horror elements, dark lighting, dramatic effects, low quality,
                blurred details, non-medical aesthetic, fantasy elements,
                supernatural appearance, distorted anatomy
                """,
                "strength": 0.3,   # Clinical precision
                "guidance_scale": 6.5,
                "steps": 25   # Reduced for memory efficiency
            }
        }
    
    def check_api_readiness(self):
        """Check if API is ready for use"""
        if not REPLICATE_AVAILABLE:
            return False, "Replicate package not installed"
        
        if not self.api_token:
            return False, "No API token found"
        
        return True, "Ready"
    
    def generate_skull_overlay(self, image_path, style="half_skull"):
        """Generate professional skull overlay using Replicate"""
        
        ready, message = self.check_api_readiness()
        if not ready:
            print(f"❌ API not ready: {message}")
            return None
        
        print(f"🧠 Generating Shutterstock-style overlay...")
        print(f"📸 Input: {image_path}")
        print(f"🎨 Style: {style}")
        
        # Get style configuration
        styles = self.get_style_configurations()
        if style not in styles:
            print(f"⚠️  Unknown style '{style}', using 'half_skull'")
            style = "half_skull"
        
        config = styles[style]
        print(f"🎯 {config['name']}: {config['description']}")
        
        try:
            print("🚀 Submitting to Replicate API...")
            print(f"⚙️  Strength: {config['strength']} (face preservation)")
            print(f"⚙️  Steps: {config['steps']} (quality)")
            
            with open(image_path, "rb") as image_file:
                output = replicate.run(
                    # Working img2img model
                    "stability-ai/stable-diffusion:db21e45d3f7023abc2a46ee38a23973f6dce16bb082a930b0c49861f96d1e5bf",
                    input={
                        "image": image_file,
                        "prompt": config["prompt"],
                        "negative_prompt": config["negative_prompt"],
                        "num_inference_steps": config["steps"],
                        "guidance_scale": config["guidance_scale"],
                        "strength": config["strength"],
                        "width": 512,
                        "height": 512
                    }
                )
            
            if output:
                result_url = output[0] if isinstance(output, list) else output
                print(f"✅ Generation successful!")
                print(f"🔗 Result URL: {result_url}")
                return result_url
            else:
                print("❌ No output received from API")
                return None
                
        except Exception as e:
            print(f"❌ API Error: {e}")
            if "billing" in str(e).lower():
                print("💳 Check your Replicate account billing/credits")
            return None
    
    def download_and_enhance(self, result_url, original_path, style):
        """Download result and add campaign branding"""
        
        try:
            print("📥 Downloading professional result...")
            response = requests.get(result_url)
            
            if response.status_code == 200:
                # Save raw result
                original_name = Path(original_path).stem
                timestamp = int(time.time())
                raw_path = self.output_dir / f"{original_name}_{style}_raw_{timestamp}.png"
                
                with open(raw_path, 'wb') as f:
                    f.write(response.content)
                
                print(f"✅ Raw result saved: {raw_path}")
                
                # Add campaign branding
                campaign_path = self.add_campaign_branding(raw_path, original_name, style)
                
                # Generate metadata
                self.generate_metadata(campaign_path, original_path, style, result_url)
                
                return campaign_path
                
            else:
                print(f"❌ Download failed: HTTP {response.status_code}")
                return None
                
        except Exception as e:
            print(f"❌ Download error: {e}")
            return None
    
    def add_campaign_branding(self, image_path, original_name, style):
        """Add subtle campaign branding"""
        
        try:
            img = Image.open(image_path)
            width, height = img.size
            
            # Create subtle overlay
            overlay = Image.new('RGBA', (width, height), (0, 0, 0, 0))
            draw = ImageDraw.Draw(overlay)
            
            # Branding size and position
            font_size = max(12, min(width, height) // 40)
            margin = font_size * 2
            
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", int(font_size * 1.2))
            except:
                font = ImageFont.load_default()
                title_font = ImageFont.load_default()
            
            # Bottom right branding (subtle)
            message_pos = (width - margin, height - margin * 3)
            draw.text(message_pos, self.campaign_message, anchor="rb",
                     fill=(255, 255, 255, 200), font=font)
            
            cta_pos = (width - margin, height - margin * 2)
            draw.text(cta_pos, self.call_to_action, anchor="rb",
                     fill=(255, 255, 255, 180), font=title_font)
            
            # Combine with original
            branded = Image.alpha_composite(img.convert('RGBA'), overlay)
            
            # Save campaign version
            campaign_path = image_path.with_name(f"{image_path.stem}_campaign.png")
            branded.save(campaign_path, "PNG", optimize=True)
            
            print(f"✅ Campaign version created: {campaign_path}")
            return campaign_path
            
        except Exception as e:
            print(f"❌ Branding error: {e}")
            return image_path
    
    def generate_metadata(self, final_path, original_path, style, result_url):
        """Generate comprehensive metadata"""
        
        styles = self.get_style_configurations()
        style_info = styles.get(style, {})
        
        metadata = {
            "campaign": {
                "name": "Beneath the Surface",
                "message": self.campaign_message,
                "call_to_action": self.call_to_action,
                "partner": "Stand Up To Racism",
                "website": "https://www.standuptoracism.org.uk/"
            },
            "generation": {
                "method": "Replicate API - Stable Diffusion",
                "style": style,
                "style_name": style_info.get("name", "Unknown"),
                "description": style_info.get("description", ""),
                "model": "stability-ai/stable-diffusion",
                "strength": style_info.get("strength", 0.3),
                "steps": style_info.get("steps", 25),
                "guidance_scale": style_info.get("guidance_scale", 7.0)
            },
            "files": {
                "original": str(original_path),
                "final": str(final_path),
                "result_url": str(result_url),  # Convert to string
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            },
            "quality": {
                "face_preservation": "Professional img2img with low strength",
                "anatomical_accuracy": "Medical visualization quality",
                "resolution": "512x512 high definition",
                "style_quality": "AI-powered professional grade"
            }
        }
        
        metadata_path = final_path.with_suffix('.json')
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"📄 Metadata saved: {metadata_path}")
    
    def show_demo(self):
        """Show demo of what results would look like"""
        
        print("🎭 SHUTTERSTOCK-STYLE DEMO")
        print("=" * 50)
        
        # Create demo image
        demo_img = Image.new('RGB', (768, 768), (245, 245, 245))
        draw = ImageDraw.Draw(demo_img)
        
        # Draw demo face with skull overlay
        center = (384, 300)
        face_radius = 120
        
        # Face side (left half)
        draw.pieslice([center[0]-face_radius, center[1]-face_radius,
                      center[0]+face_radius, center[1]+face_radius],
                     start=90, end=270, fill=(220, 200, 180), outline=(200, 180, 160))
        
        # Skull side (right half) 
        draw.pieslice([center[0]-face_radius, center[1]-face_radius,
                      center[0]+face_radius, center[1]+face_radius],
                     start=270, end=90, fill=(240, 240, 240), outline=(200, 200, 200))
        
        # Add facial features
        # Eyes
        draw.ellipse([center[0]-40, center[1]-30, center[0]-20, center[1]-10], fill=(100, 100, 100))
        draw.ellipse([center[0]+20, center[1]-30, center[0]+40, center[1]-10], fill=(50, 50, 50))
        
        # Nose
        draw.polygon([(center[0], center[1]-10), (center[0]-8, center[1]+10), 
                     (center[0]+8, center[1]+10)], fill=(200, 180, 160))
        
        try:
            title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
        except:
            title_font = ImageFont.load_default()
            font = ImageFont.load_default()
        
        # Demo text
        draw.text((384, 80), "PROFESSIONAL SKULL OVERLAY", anchor="mm", 
                 fill=(60, 60, 60), font=title_font)
        
        draw.text((384, 120), "Shutterstock Quality with Replicate API", anchor="mm", 
                 fill=(100, 100, 100), font=font)
        
        draw.text((384, 500), self.campaign_message, anchor="mm", 
                 fill=(80, 80, 80), font=font)
        
        draw.text((384, 580), "🔑 Get $10 FREE credits at replicate.com", anchor="mm", 
                 fill=(50, 150, 50), font=font)
        
        draw.text((384, 620), "💰 ~$0.005 per professional image", anchor="mm", 
                 fill=(150, 50, 50), font=font)
        
        draw.text((384, 660), self.call_to_action, anchor="mm", 
                 fill=(200, 50, 50), font=font)
        
        # Save demo
        demo_path = self.output_dir / "shutterstock_demo.png"
        demo_img.save(demo_path, "PNG")
        
        print(f"🎨 Demo saved: {demo_path}")
        print("\n🚀 Ready for real generation!")
        print("💡 Steps to get started:")
        print("1. Sign up: https://replicate.com/ (get $10 free)")
        print("2. Get token: https://replicate.com/account/api-tokens")
        print("3. Set: export REPLICATE_API_TOKEN='your_token'")
        print("4. Run: python shutterstock_generator.py photo.jpg half_skull")
        
        return demo_path

def main():
    """Main function"""
    
    print("🧠" + "="*60 + "🧠")
    print("🌟    SHUTTERSTOCK-STYLE SKULL OVERLAY GENERATOR    🌟")
    print("🤖    Professional Medical Visualization via API    🤖")
    print("💫    'Different faces, same foundation'            💫")
    print("🧠" + "="*60 + "🧠")
    print()
    
    generator = ShutterstockStyleGenerator()
    
    if len(sys.argv) < 2:
        print("📋 Usage:")
        print("  python shutterstock_generator.py photo.jpg half_skull")
        print("  python shutterstock_generator.py photo.jpg anatomical")
        print("  python shutterstock_generator.py photo.jpg medical_precision")
        print("  python shutterstock_generator.py demo")
        print()
        
        # Show available styles
        styles = generator.get_style_configurations()
        print("🎨 Available styles:")
        for style_key, style_info in styles.items():
            print(f"  • {style_key}: {style_info['name']}")
            print(f"    {style_info['description']}")
        print()
        
        generator.show_demo()
        return
    
    if sys.argv[1] == "demo":
        generator.show_demo()
        return
    
    image_path = sys.argv[1]
    style = sys.argv[2] if len(sys.argv) > 2 else "half_skull"
    
    if not Path(image_path).exists():
        print(f"❌ Image not found: {image_path}")
        return
    
    # Check API readiness
    ready, message = generator.check_api_readiness()
    if not ready:
        print(f"❌ {message}")
        if "token" in message:
            print("🔑 Get free token at: https://replicate.com/account/api-tokens")
            print("💰 $10 free credits = ~2000 images!")
        generator.show_demo()
        return
    
    print(f"🎯 Processing: {image_path}")
    print(f"🎨 Style: {style}")
    
    # Generate skull overlay
    result_url = generator.generate_skull_overlay(image_path, style)
    
    if result_url:
        # Download and enhance
        final_path = generator.download_and_enhance(result_url, image_path, style)
        
        if final_path:
            print(f"\n🎉 SUCCESS! Professional result ready:")
            print(f"📁 {final_path}")
            print(f"📊 Check {generator.output_dir}/ for all files")
            print(f"\n🌟 Shutterstock-quality skull overlay complete!")
            print(f"💫 Ready for anti-racism campaign!")
        else:
            print("❌ Post-processing failed")
    else:
        print("❌ Generation failed")

if __name__ == "__main__":
    main()
