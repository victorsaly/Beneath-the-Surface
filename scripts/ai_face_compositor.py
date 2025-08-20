#!/usr/bin/env python3
"""
AI-Powered Face Generator + Skeleton Compositor
Combines DALL-E 3 face generation with professional photo compositing

This creates completely AI-generated realistic faces and then applies
our proven skeleton compositing pipeline for campaign images.
"""

import os
import sys
import json
import requests
from datetime import datetime
import base64
from PIL import Image
import io
import subprocess
import argparse

class AIFaceCompositor:
    def __init__(self, debug=False):
        """Initialize AI face generator and compositor"""
        self.debug = debug
        
        # Campaign configuration
        self.campaign_config = {
            "name": "Beneath the Surface",
            "message": "Different faces, same foundation",
            "call_to_action": "Take Part",
            "organization": "Stand Up To Racism",
            "website": "https://www.standuptoracism.org.uk/"
        }
        
        # AI generation parameters
        self.ai_params = {
            "model": "dall-e-3",
            "quality": "hd",
            "style": "natural",
            "size": "1024x1024"
        }
        
        # Diverse face prompts for anti-racism campaign
        self.face_prompts = [
            {
                "name": "diverse_young_professional",
                "prompt": "Professional headshot of a young diverse person, age 25-30, looking directly at camera with a confident smile, natural lighting, clean background, photorealistic, high quality portrait photography"
            },
            {
                "name": "mature_multicultural_leader", 
                "prompt": "Portrait of a mature multicultural business leader, age 40-50, warm expression, professional attire, natural skin tone, direct eye contact, studio lighting, photorealistic"
            },
            {
                "name": "young_diverse_student",
                "prompt": "Natural portrait of a young diverse college student, age 20-25, genuine smile, casual but neat appearance, soft natural lighting, photorealistic headshot"
            },
            {
                "name": "middle_aged_professional",
                "prompt": "Professional portrait of a middle-aged diverse person, age 35-45, kind eyes, business casual attire, natural expression, high quality photography"
            },
            {
                "name": "diverse_healthcare_worker",
                "prompt": "Portrait of a diverse healthcare professional, age 30-40, compassionate expression, professional medical attire, natural lighting, photorealistic"
            },
            {
                "name": "young_diverse_artist",
                "prompt": "Creative portrait of a young diverse artist, age 22-28, expressive eyes, artistic casual style, natural bohemian background, photorealistic"
            }
        ]
    
    def log(self, message):
        """Debug logging"""
        if self.debug:
            print(f"[DEBUG] {message}")
    
    def generate_ai_face(self, prompt_config, api_key=None):
        """Generate realistic face using DALL-E 3"""
        try:
            if not api_key:
                # Check for API key in environment
                api_key = os.getenv('OPENAI_API_KEY')
                if not api_key:
                    print("❌ OpenAI API key not found. Please set OPENAI_API_KEY environment variable")
                    print("   export OPENAI_API_KEY='your-api-key-here'")
                    return None
            
            print(f"🤖 Generating AI face: {prompt_config['name']}")
            self.log(f"Prompt: {prompt_config['prompt']}")
            
            headers = {
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json"
            }
            
            payload = {
                "model": self.ai_params["model"],
                "prompt": prompt_config["prompt"],
                "n": 1,
                "size": self.ai_params["size"],
                "quality": self.ai_params["quality"],
                "style": self.ai_params["style"]
            }
            
            response = requests.post(
                "https://api.openai.com/v1/images/generations",
                headers=headers,
                json=payload,
                timeout=60
            )
            
            if response.status_code == 200:
                result = response.json()
                image_url = result['data'][0]['url']
                
                # Download the generated image
                img_response = requests.get(image_url, timeout=30)
                if img_response.status_code == 200:
                    # Save original AI face
                    face_dir = "ai_generated_faces"
                    os.makedirs(face_dir, exist_ok=True)
                    
                    face_filename = f"{prompt_config['name']}_ai_face.png"
                    face_path = os.path.join(face_dir, face_filename)
                    
                    with open(face_path, 'wb') as f:
                        f.write(img_response.content)
                    
                    print(f"   ✅ AI face generated: {face_path}")
                    return face_path
                else:
                    print(f"   ❌ Failed to download generated image")
                    return None
            else:
                print(f"   ❌ API Error: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"❌ Error generating AI face: {e}")
            return None
    
    def composite_ai_face(self, ai_face_path, skeleton_style="classic", compositor="enhanced"):
        """Apply skeleton compositing to AI-generated face"""
        try:
            if not os.path.exists(ai_face_path):
                print(f"❌ AI face not found: {ai_face_path}")
                return None
            
            # Select skeleton overlay
            skeleton_path = f"../outputs/quality_tests/test_images/skeleton/{skeleton_style}_skeleton.png"
            if not os.path.exists(skeleton_path):
                print(f"❌ Skeleton overlay not found: {skeleton_path}")
                return None
            
            # Generate output path
            base_name = os.path.splitext(os.path.basename(ai_face_path))[0]
            output_filename = f"{base_name}_{skeleton_style}_campaign.png"
            output_path = f"../outputs/quality_tests/test_images/output/{output_filename}"
            
            print(f"🎨 Compositing AI face with {skeleton_style} skeleton...")
            
            # Choose compositor script
            if compositor == "enhanced":
                script = "../enhanced-photo-compositor.py"
            elif compositor == "basic":
                script = "../simplified-photo-compositor.py"
            else:
                script = "../enhanced-photo-compositor.py"  # Default to enhanced
            
            # Run compositor
            cmd = [
                "python", script,
                ai_face_path,
                skeleton_path,
                "-o", output_path
            ]
            
            result = subprocess.run(
                cmd, 
                capture_output=True, 
                text=True,
                cwd="."
            )
            
            if result.returncode == 0:
                print(f"   ✅ Campaign image created: {output_path}")
                return output_path
            else:
                print(f"   ❌ Compositing failed: {result.stderr}")
                return None
                
        except Exception as e:
            print(f"❌ Error in AI face compositing: {e}")
            return None
    
    def generate_ai_campaign_series(self, api_key=None, num_faces=3):
        """Generate a series of AI faces and create campaign images"""
        try:
            print(f"🎭 Generating AI Campaign Series for '{self.campaign_config['name']}'")
            print("=" * 70)
            print(f"📝 Message: '{self.campaign_config['message']}'")
            print(f"🤝 Partner: {self.campaign_config['organization']}")
            print(f"🎯 Generating {num_faces} diverse AI faces for campaign\n")
            
            # Select diverse prompts
            selected_prompts = self.face_prompts[:num_faces]
            generated_campaigns = []
            
            for i, prompt_config in enumerate(selected_prompts, 1):
                print(f"🎨 Creating Campaign Image {i}/{num_faces}")
                print(f"   Profile: {prompt_config['name']}")
                
                # Generate AI face
                ai_face_path = self.generate_ai_face(prompt_config, api_key)
                if not ai_face_path:
                    print(f"   ❌ Skipping due to generation failure\n")
                    continue
                
                # Create campaign variations
                variations = [
                    ("classic", "enhanced"),
                    ("artistic", "enhanced"),
                    ("bold", "enhanced")
                ]
                
                campaign_images = []
                for skeleton_style, compositor in variations:
                    campaign_path = self.composite_ai_face(
                        ai_face_path, 
                        skeleton_style, 
                        compositor
                    )
                    if campaign_path:
                        campaign_images.append(campaign_path)
                
                if campaign_images:
                    generated_campaigns.append({
                        "profile": prompt_config['name'],
                        "ai_face": ai_face_path,
                        "campaign_images": campaign_images
                    })
                    print(f"   ✅ Generated {len(campaign_images)} campaign variations\n")
                else:
                    print(f"   ❌ No campaign images generated\n")
            
            return generated_campaigns
            
        except Exception as e:
            print(f"❌ Error in AI campaign series generation: {e}")
            return []
    
    def create_ai_campaign_gallery(self, generated_campaigns):
        """Create a gallery showcasing AI-generated campaign images"""
        try:
            if not generated_campaigns:
                print("❌ No campaigns to showcase")
                return None
            
            print("📸 Creating AI Campaign Gallery...")
            
            from PIL import Image, ImageDraw, ImageFont
            
            # Gallery settings
            thumb_size = 180
            margin = 20
            text_height = 40
            title_height = 80
            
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
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 11)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
            
            # Title
            title = 'AI-Generated "Beneath the Surface" Campaign'
            subtitle = 'Different faces, same foundation - Powered by AI + Professional Compositing'
            
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (gallery_width - title_width) // 2
            
            draw.text((title_x, 15), title, fill='black', font=title_font)
            draw.text((title_x, 40), subtitle, fill='gray', font=label_font)
            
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
                        style = os.path.basename(campaign_img_path).split('_')[2]  # Extract style
                        label = f"{campaign['profile'][:8]}_{style}"
                        label_y = y + thumb_size + 5
                        label_x = x + (thumb_size - len(label) * 5) // 2
                        draw.text((label_x, label_y), label, fill='black', font=label_font)
                        
                        img_idx += 1
            
            # Footer
            footer_y = gallery_height - 25
            footer_text = "🤖 AI-Generated Faces + 🎭 Professional Compositing = 🌟 Campaign Ready"
            footer_bbox = draw.textbbox((0, 0), footer_text, font=label_font)
            footer_width = footer_bbox[2] - footer_bbox[0]
            footer_x = (gallery_width - footer_width) // 2
            
            draw.text((footer_x, footer_y), footer_text, fill='darkblue', font=label_font)
            
            # Save
            gallery_path = "../outputs/quality_tests/test_images/output/ai_campaign_gallery.png"
            gallery.save(gallery_path)
            print(f"   ✅ AI campaign gallery created: {gallery_path}")
            
            return gallery_path
            
        except Exception as e:
            print(f"   ❌ Error creating AI gallery: {e}")
            return None
    
    def save_campaign_metadata(self, generated_campaigns):
        """Save comprehensive metadata about the AI campaign generation"""
        try:
            metadata = {
                "campaign": self.campaign_config,
                "ai_generation": {
                    "timestamp": datetime.now().isoformat(),
                    "model": self.ai_params["model"],
                    "quality": self.ai_params["quality"],
                    "total_faces_generated": len(generated_campaigns),
                    "total_campaign_images": sum(len(c['campaign_images']) for c in generated_campaigns)
                },
                "generated_profiles": []
            }
            
            for campaign in generated_campaigns:
                profile_data = {
                    "profile_name": campaign['profile'],
                    "ai_face_path": campaign['ai_face'],
                    "campaign_variations": len(campaign['campaign_images']),
                    "campaign_images": campaign['campaign_images']
                }
                metadata['generated_profiles'].append(profile_data)
            
            metadata_path = "../outputs/quality_tests/test_images/output/ai_campaign_metadata.json"
            with open(metadata_path, 'w') as f:
                json.dump(metadata, f, indent=2)
            
            print(f"📊 AI campaign metadata saved: {metadata_path}")
            return metadata_path
            
        except Exception as e:
            print(f"❌ Error saving metadata: {e}")
            return None

def main():
    """Main AI face generation and compositing"""
    parser = argparse.ArgumentParser(
        description='AI-Powered Face Generator + Skeleton Compositor',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Features:
  • Generate diverse, realistic faces using DALL-E 3
  • Apply professional skeleton compositing
  • Create complete campaign image series
  • Support for multiple styles (classic, artistic, bold)
  • Professional gallery generation
  • Complete metadata tracking

Setup:
  export OPENAI_API_KEY='your-api-key-here'

Examples:
  python ai_face_compositor.py --generate 3
  python ai_face_compositor.py --generate 5 --debug
  python ai_face_compositor.py --single diverse_young_professional

Campaign: "Different faces, same foundation"
        """
    )
    
    parser.add_argument('--generate', type=int, help='Generate N diverse AI faces and campaign images')
    parser.add_argument('--single', help='Generate single AI face by profile name')
    parser.add_argument('--list-profiles', action='store_true', help='List available face profiles')
    parser.add_argument('--debug', action='store_true', help='Enable debug output')
    parser.add_argument('--api-key', help='OpenAI API key (or use OPENAI_API_KEY env var)')
    
    args = parser.parse_args()
    
    # Create compositor
    compositor = AIFaceCompositor(debug=args.debug)
    
    if args.list_profiles:
        print("📋 Available AI Face Profiles:")
        for i, profile in enumerate(compositor.face_prompts, 1):
            print(f"   {i}. {profile['name']}")
            print(f"      {profile['prompt'][:80]}...")
            print()
        return 0
    
    if args.single:
        # Generate single face
        profile = next((p for p in compositor.face_prompts if p['name'] == args.single), None)
        if not profile:
            print(f"❌ Profile '{args.single}' not found. Use --list-profiles to see available profiles.")
            return 1
        
        print(f"🎭 Generating single AI face: {args.single}")
        ai_face_path = compositor.generate_ai_face(profile, args.api_key)
        if ai_face_path:
            # Create one campaign image
            campaign_path = compositor.composite_ai_face(ai_face_path, "classic", "enhanced")
            if campaign_path:
                print(f"🌟 Single AI campaign image ready: {campaign_path}")
                return 0
        return 1
    
    if args.generate:
        # Generate series
        campaigns = compositor.generate_ai_campaign_series(args.api_key, args.generate)
        
        if campaigns:
            # Create gallery
            gallery_path = compositor.create_ai_campaign_gallery(campaigns)
            
            # Save metadata
            metadata_path = compositor.save_campaign_metadata(campaigns)
            
            print(f"\n🌟 AI Campaign Series Complete!")
            print(f"📊 Generated {len(campaigns)} diverse AI profiles")
            print(f"🎨 Created {sum(len(c['campaign_images']) for c in campaigns)} campaign images")
            if gallery_path:
                print(f"📸 Gallery: {gallery_path}")
            if metadata_path:
                print(f"📄 Metadata: {metadata_path}")
            
            print(f"\n🎯 Message: '{compositor.campaign_config['message']}'")
            print(f"🤝 Support: {compositor.campaign_config['website']}")
            
            return 0
        else:
            print("❌ No AI campaigns generated")
            return 1
    
    # Default: show help
    parser.print_help()
    return 0

if __name__ == "__main__":
    sys.exit(main())
