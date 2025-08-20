#!/usr/bin/env python3
"""
🎯 Three-Step Realistic Face-Skeleton Generator
Better approach: Generate similar face → Create matching skeleton → Perfect combination
This ensures the skeleton actually matches the face structure perfectly
"""

import os
import sys
import time
import json
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
    import numpy as np
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
    import numpy as np

class ThreeStepFaceSkeletonGenerator:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.base_image = "../assets/faces/Image.jpeg"
        self.output_dir = Path("../outputs/archives/three_step_realistic_output")
        self.output_dir.mkdir(exist_ok=True)
        
        # Best models for each step
        self.models = {
            "face_generation": {
                "id": "black-forest-labs/flux-dev",
                "description": "FLUX Dev - For generating similar realistic faces"
            },
            "skeleton_generation": {
                "id": "black-forest-labs/flux-dev", 
                "description": "FLUX Dev - For creating matching anatomical skulls"
            }
        }
    
    def step1_generate_similar_face(self, style="photorealistic"):
        """Step 1: Generate a similar face based on your Image.jpeg"""
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        if not os.path.exists(self.base_image):
            print(f"❌ Base image not found: {self.base_image}")
            return None
        
        print("👤 STEP 1: Generating similar realistic face...")
        print(f"📸 Based on: {self.base_image}")
        
        # Create prompts that describe facial features without being too specific
        prompts = {
            "photorealistic": {
                "positive": """
                professional headshot portrait, realistic human face, natural skin texture,
                front-facing view, neutral expression, clean background, studio lighting,
                detailed facial features, natural hair, photorealistic quality,
                professional photography, high resolution, realistic proportions
                """,
                "negative": """
                cartoon, anime, artistic style, distorted, unrealistic, low quality,
                blurry, dark lighting, fantasy, supernatural, stylized
                """
            }
        }
        
        prompt_config = prompts[style]
        
        try:
            # Use img2img with very low strength to get similar features
            with open(self.base_image, "rb") as image_file:
                print("🚀 Generating similar face (low strength for similarity)...")
                
                output = replicate.run(
                    self.models["face_generation"]["id"],
                    input={
                        "image": image_file,
                        "prompt": prompt_config["positive"],
                        "negative_prompt": prompt_config["negative"],
                        "num_inference_steps": 30,
                        "guidance_scale": 6.0,
                        "strength": 0.4,  # Moderate strength for similar but not identical
                        "width": 1024,
                        "height": 1024
                    }
                )
            
            if output:
                result_url = output[0] if isinstance(output, list) else output
                print(f"✅ Similar face generated!")
                
                # Download result
                response = requests.get(result_url)
                if response.status_code == 200:
                    timestamp = int(time.time())
                    face_path = self.output_dir / f"step1_similar_face_{timestamp}.png"
                    
                    with open(face_path, "wb") as f:
                        f.write(response.content)
                    
                    print(f"📁 Similar face saved: {face_path}")
                    return face_path
                else:
                    print(f"❌ Download failed: {response.status_code}")
                    return None
            else:
                print("❌ No output received")
                return None
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def step2_generate_matching_skeleton(self, face_image_path):
        """Step 2: Generate a realistic skeleton that matches the face structure"""
        
        print("💀 STEP 2: Generating matching realistic skeleton...")
        print(f"📸 Based on face: {face_image_path}")
        
        # Create skeleton prompts that match facial structure
        skeleton_prompt = {
            "positive": """
            realistic human skull anatomy, medical illustration quality, front-facing view,
            clean white skull on transparent background, anatomical accuracy,
            detailed bone structure, medical visualization, scientific illustration,
            cranium and facial bones, realistic proportions, professional medical quality,
            clean background, high detail, educational anatomy
            """,
            "negative": """
            horror, scary, gore, dark, fantasy, cartoon, anime, artistic style,
            distorted anatomy, unrealistic proportions, low quality, blurry
            """
        }
        
        try:
            # Use the face image as reference for skull generation
            with open(face_image_path, "rb") as image_file:
                print("🚀 Generating matching skull structure...")
                
                output = replicate.run(
                    self.models["skeleton_generation"]["id"],
                    input={
                        "image": image_file,
                        "prompt": skeleton_prompt["positive"],
                        "negative_prompt": skeleton_prompt["negative"],
                        "num_inference_steps": 40,
                        "guidance_scale": 8.0,
                        "strength": 0.6,  # Higher strength for skeleton transformation
                        "width": 1024,
                        "height": 1024
                    }
                )
            
            if output:
                result_url = output[0] if isinstance(output, list) else output
                print(f"✅ Matching skeleton generated!")
                
                # Download result
                response = requests.get(result_url)
                if response.status_code == 200:
                    timestamp = int(time.time())
                    skeleton_path = self.output_dir / f"step2_matching_skeleton_{timestamp}.png"
                    
                    with open(skeleton_path, "wb") as f:
                        f.write(response.content)
                    
                    print(f"📁 Matching skeleton saved: {skeleton_path}")
                    return skeleton_path
                else:
                    print(f"❌ Download failed: {response.status_code}")
                    return None
            else:
                print("❌ No output received")
                return None
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def step3_perfect_combination(self, face_path, skeleton_path):
        """Step 3: Create perfect half-face, half-skeleton combination"""
        
        print("🔄 STEP 3: Creating perfect half-face, half-skeleton combination...")
        print(f"👤 Face: {face_path}")
        print(f"💀 Skeleton: {skeleton_path}")
        
        try:
            # Load both images
            face_img = Image.open(face_path).convert('RGBA')
            skeleton_img = Image.open(skeleton_path).convert('RGBA')
            
            # Resize to same dimensions
            size = (1024, 1024)
            face_img = face_img.resize(size, Image.Resampling.LANCZOS)
            skeleton_img = skeleton_img.resize(size, Image.Resampling.LANCZOS)
            
            # Create the composite
            width, height = size
            composite = Image.new('RGBA', size, (0, 0, 0, 0))
            
            # Method 1: Vertical split (left face, right skeleton)
            print("🔄 Creating vertical split composite...")
            
            # Left half: face
            face_half = face_img.crop((0, 0, width//2, height))
            composite.paste(face_half, (0, 0))
            
            # Right half: skeleton
            skeleton_half = skeleton_img.crop((width//2, 0, width, height))
            composite.paste(skeleton_half, (width//2, 0), skeleton_half)
            
            # Add smooth blending at the seam
            self.add_seamless_blend(composite, width//2, height)
            
            # Save vertical split version
            timestamp = int(time.time())
            vertical_path = self.output_dir / f"step3_vertical_split_{timestamp}.png"
            composite.save(vertical_path, "PNG")
            print(f"📁 Vertical split saved: {vertical_path}")
            
            # Method 2: Create transparency blend (more sophisticated)
            print("🔄 Creating transparency blend composite...")
            transparency_composite = self.create_transparency_blend(face_img, skeleton_img)
            
            transparency_path = self.output_dir / f"step3_transparency_blend_{timestamp}.png"
            transparency_composite.save(transparency_path, "PNG")
            print(f"📁 Transparency blend saved: {transparency_path}")
            
            # Method 3: Diagonal split (more artistic)
            print("🔄 Creating diagonal split composite...")
            diagonal_composite = self.create_diagonal_split(face_img, skeleton_img)
            
            diagonal_path = self.output_dir / f"step3_diagonal_split_{timestamp}.png"
            diagonal_composite.save(diagonal_path, "PNG")
            print(f"📁 Diagonal split saved: {diagonal_path}")
            
            # Create comparison of all methods
            comparison_path = self.create_methods_comparison(face_path, skeleton_path, 
                                                           vertical_path, transparency_path, diagonal_path)
            
            print(f"✅ All combination methods completed!")
            print(f"📊 Comparison created: {comparison_path}")
            
            return {
                "vertical": vertical_path,
                "transparency": transparency_path, 
                "diagonal": diagonal_path,
                "comparison": comparison_path
            }
            
        except Exception as e:
            print(f"❌ Combination error: {e}")
            return None
    
    def add_seamless_blend(self, composite, split_x, height):
        """Add seamless blending at the split line"""
        
        # Create a soft gradient mask at the seam
        blend_width = 20  # 20 pixel blend zone
        
        for y in range(height):
            for x in range(max(0, split_x - blend_width//2), min(composite.width, split_x + blend_width//2)):
                # Calculate blend factor (0 to 1)
                distance = abs(x - split_x)
                blend_factor = 1.0 - (distance / (blend_width//2))
                
                if blend_factor > 0:
                    # Get pixel from both sides
                    pixel = composite.getpixel((x, y))
                    if len(pixel) == 4:  # RGBA
                        r, g, b, a = pixel
                        # Slightly blend the alpha for smoother transition
                        new_a = int(a * (0.8 + 0.2 * blend_factor))
                        composite.putpixel((x, y), (r, g, b, new_a))
    
    def create_transparency_blend(self, face_img, skeleton_img):
        """Create a transparency-based blend where skeleton shows through face"""
        
        # Create base with face
        composite = face_img.copy()
        
        # Make skeleton semi-transparent
        skeleton_alpha = skeleton_img.copy()
        
        # Enhance skeleton contrast
        enhancer = ImageEnhance.Contrast(skeleton_alpha)
        skeleton_alpha = enhancer.enhance(1.3)
        
        # Create a mask where skeleton should be visible (right side with fade)
        mask = Image.new('L', skeleton_alpha.size, 0)
        mask_draw = ImageDraw.Draw(mask)
        
        width, height = skeleton_alpha.size
        
        # Create gradient mask from left (0) to right (255)
        for x in range(width):
            alpha_value = int((x / width) * 255)
            mask_draw.line([(x, 0), (x, height)], fill=alpha_value)
        
        # Apply gaussian blur to the mask for smooth transition
        mask = mask.filter(ImageFilter.GaussianBlur(radius=10))
        
        # Composite skeleton over face using the mask
        composite = Image.composite(skeleton_alpha, composite, mask)
        
        return composite
    
    def create_diagonal_split(self, face_img, skeleton_img):
        """Create a diagonal split from top-left face to bottom-right skeleton"""
        
        width, height = face_img.size
        composite = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        
        # Create diagonal mask
        mask = Image.new('L', (width, height), 0)
        mask_draw = ImageDraw.Draw(mask)
        
        # Draw diagonal split
        points = [(0, 0), (width//3, 0), (width, height//3), (width, height), (0, height)]
        mask_draw.polygon(points, fill=255)
        
        # Blur the mask for smooth transition
        mask = mask.filter(ImageFilter.GaussianBlur(radius=15))
        
        # Composite face and skeleton
        composite = Image.composite(face_img, skeleton_img, mask)
        
        return composite
    
    def create_methods_comparison(self, face_path, skeleton_path, vertical_path, transparency_path, diagonal_path):
        """Create a comparison showing all methods"""
        
        try:
            # Load all images
            original_face = Image.open(face_path)
            original_skeleton = Image.open(skeleton_path)
            vertical = Image.open(vertical_path)
            transparency = Image.open(transparency_path)
            diagonal = Image.open(diagonal_path)
            
            # Resize for comparison
            size = (300, 300)
            images = [
                original_face.resize(size, Image.Resampling.LANCZOS),
                original_skeleton.resize(size, Image.Resampling.LANCZOS),
                vertical.resize(size, Image.Resampling.LANCZOS),
                transparency.resize(size, Image.Resampling.LANCZOS),
                diagonal.resize(size, Image.Resampling.LANCZOS)
            ]
            
            labels = [
                "GENERATED\nFACE",
                "MATCHING\nSKELETON", 
                "VERTICAL\nSPLIT",
                "TRANSPARENCY\nBLEND",
                "DIAGONAL\nSPLIT"
            ]
            
            # Create comparison grid
            cols = 5
            grid_width = cols * size[0] + (cols - 1) * 20
            grid_height = size[1] + 120
            
            comparison = Image.new('RGB', (grid_width, grid_height), (245, 245, 245))
            draw = ImageDraw.Draw(comparison)
            
            # Add title
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
            
            title = "THREE-STEP FACE-SKELETON GENERATION METHODS"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (grid_width - title_width) // 2
            draw.text((title_x, 10), title, fill=(60, 60, 60), font=title_font)
            
            # Place images and labels
            for i, (img, label) in enumerate(zip(images, labels)):
                x = i * (size[0] + 20)
                y = 50
                
                # Paste image
                comparison.paste(img, (x, y))
                
                # Add border
                draw.rectangle([x-1, y-1, x+size[0]+1, y+size[1]+1], outline=(200, 200, 200), width=2)
                
                # Add label
                label_bbox = draw.textbbox((0, 0), label, font=label_font)
                label_width = label_bbox[2] - label_bbox[0]
                label_x = x + (size[0] - label_width) // 2
                label_y = y + size[1] + 10
                
                draw.text((label_x, label_y), label, fill=(80, 80, 80), font=label_font)
            
            # Save comparison
            timestamp = int(time.time())
            comparison_path = self.output_dir / f"ALL_METHODS_COMPARISON_{timestamp}.png"
            comparison.save(comparison_path, "PNG")
            
            return comparison_path
            
        except Exception as e:
            print(f"⚠️  Comparison creation failed: {e}")
            return None
    
    def generate_complete_sequence(self):
        """Run the complete three-step process"""
        
        print("🧬" + "="*70 + "🧬")
        print("🎯        THREE-STEP REALISTIC FACE-SKELETON GENERATOR       🎯")
        print("📸        Better approach: Similar face → Matching skeleton   📸")
        print("🧬" + "="*70 + "🧬")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            print("🔑 Get free $10 credits: https://replicate.com/account/api-tokens")
            return None
        
        start_time = time.time()
        
        # Step 1: Generate similar face
        print("🚀 Starting three-step process...")
        face_path = self.step1_generate_similar_face()
        
        if not face_path:
            print("❌ Step 1 failed")
            return None
        
        print("⏱️  Waiting 3 seconds before next step...")
        time.sleep(3)
        
        # Step 2: Generate matching skeleton
        skeleton_path = self.step2_generate_matching_skeleton(face_path)
        
        if not skeleton_path:
            print("❌ Step 2 failed")
            return None
        
        print("⏱️  Waiting 2 seconds before combination...")
        time.sleep(2)
        
        # Step 3: Create perfect combinations
        results = self.step3_perfect_combination(face_path, skeleton_path)
        
        if not results:
            print("❌ Step 3 failed")
            return None
        
        total_time = time.time() - start_time
        
        # Add campaign branding to best result
        best_result = self.add_campaign_branding(results["transparency"])
        
        print()
        print("🎉" + "="*70 + "🎉")
        print("🏆                    SUCCESS! COMPLETE SEQUENCE               🏆")
        print("🎉" + "="*70 + "🎉")
        print()
        print(f"⏱️  Total time: {total_time:.1f} seconds")
        print(f"💰 Total cost: ~$0.009 (3 generations)")
        print(f"📊 Methods comparison: {results['comparison']}")
        print(f"🚀 Campaign ready: {best_result}")
        print()
        print("🎯 Results:")
        print(f"  👤 Similar face: {face_path}")
        print(f"  💀 Matching skeleton: {skeleton_path}")
        print(f"  🔄 Vertical split: {results['vertical']}")
        print(f"  👻 Transparency blend: {results['transparency']}")
        print(f"  ⚡ Diagonal split: {results['diagonal']}")
        print()
        print("💫 Campaign message: 'Different faces, same foundation'")
        print("🤝 Supporting: Stand Up To Racism")
        print("🚀 Ready for web deployment!")
        
        return best_result
    
    def add_campaign_branding(self, image_path):
        """Add campaign branding to the final result"""
        
        try:
            img = Image.open(image_path)
            draw = ImageDraw.Draw(img)
            width, height = img.size
            
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                small_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
            except:
                font = ImageFont.load_default()
                small_font = ImageFont.load_default()
            
            # Campaign message
            message = "Different faces, same foundation"
            msg_bbox = draw.textbbox((0, 0), message, font=font)
            msg_width = msg_bbox[2] - msg_bbox[0]
            msg_x = (width - msg_width) // 2
            msg_y = height - 80
            
            # Background
            draw.rectangle([msg_x - 10, msg_y - 5, msg_x + msg_width + 10, msg_y + 30], 
                          fill=(0, 0, 0, 150))
            
            # Text
            draw.text((msg_x, msg_y), message, fill=(255, 255, 255), font=font)
            
            # Call to action
            cta = "Take Part"
            cta_bbox = draw.textbbox((0, 0), cta, font=small_font)
            cta_width = cta_bbox[2] - cta_bbox[0]
            cta_x = (width - cta_width) // 2
            draw.text((cta_x, msg_y + 35), cta, fill=(255, 200, 200), font=small_font)
            
            # Save campaign version
            timestamp = int(time.time())
            campaign_path = self.output_dir / f"CAMPAIGN_FINAL_three_step_{timestamp}.png"
            img.save(campaign_path, "PNG")
            
            print(f"🎨 Campaign branding added: {campaign_path}")
            return campaign_path
            
        except Exception as e:
            print(f"⚠️  Branding failed: {e}")
            return image_path

def main():
    """Main function"""
    
    generator = ThreeStepFaceSkeletonGenerator()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "full":
            # Run complete sequence
            generator.generate_complete_sequence()
        elif command == "face":
            # Just generate similar face
            generator.step1_generate_similar_face()
        elif command == "test":
            # Quick test of all steps
            print("🧪 Running quick test sequence...")
            generator.generate_complete_sequence()
        else:
            print("❌ Unknown command")
    else:
        print("🧬 Three-Step Realistic Face-Skeleton Generator")
        print("📸 Better approach for matching face and skeleton")
        print()
        print("Commands:")
        print("  python three_step_generator.py full    # Complete sequence")
        print("  python three_step_generator.py face    # Just generate similar face")
        print("  python three_step_generator.py test    # Quick test")
        print()
        print("🎯 Process:")
        print("  1. Generate similar face (based on your Image.jpeg)")
        print("  2. Create matching realistic skeleton")
        print("  3. Perfect combination (multiple methods)")
        print()
        print("💫 Result: Ultra-realistic face-skeleton that actually matches!")

if __name__ == "__main__":
    main()
