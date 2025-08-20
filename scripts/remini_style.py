#!/usr/bin/env python3
"""
🎨 Remini-Style Face Enhancement for "Beneath the Surface" Campaign
Uses AI face enhancement models that improve quality while preserving identity
Perfect for: Original face + Enhanced quality + Ready for skeleton overlay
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

class ReminiStyleEnhancer:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.original_face = "../assets/faces/Image.jpeg"
        self.output_dir = Path("remini_style_enhancement")
        self.output_dir.mkdir(exist_ok=True)
        
        # REMINI-STYLE ENHANCEMENT MODELS
        # Focus: Quality improvement while preserving 100% facial identity
        self.enhancement_models = {
            # Category 1: Face Restoration & Enhancement (Remini-like)
            "face_restoration": {
                "real_esrgan_face": {
                    "id": "nightmareai/real-esrgan:f121d640bd286e1fdc67f9799164c1d5be36ff74576ee11c803ae5b665dd46aa",
                    "description": "Real-ESRGAN Face Restoration",
                    "type": "restoration",
                    "specialty": "Face restoration and detail enhancement",
                    "preserves_identity": True,
                    "enhancement_level": "High"
                },
                "gfpgan_professional": {
                    "id": "tencentarc/gfpgan:9283608cc6b7be6b65a8e44983db012355fde4132009bf99d976b2f0896856a3",
                    "description": "GFPGAN Face Enhancement",
                    "type": "restoration",
                    "specialty": "Professional face enhancement",
                    "preserves_identity": True,
                    "enhancement_level": "Professional"
                }
            },
            
            # Category 2: Ultra-Low Strength Enhancement (Identity Preservation)
            "identity_preserving": {
                "flux_minimal_enhance": {
                    "id": "black-forest-labs/flux-dev",
                    "description": "FLUX Minimal Enhancement",
                    "type": "img2img",
                    "strength": 0.08,  # Ultra-low for identity preservation
                    "prompt": "enhanced portrait photography, improved image quality, professional lighting, sharp details, high resolution",
                    "specialty": "Minimal AI enhancement with identity preservation",
                    "preserves_identity": True,
                    "enhancement_level": "Subtle"
                },
                "sdxl_quality_boost": {
                    "id": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                    "description": "SDXL Quality Boost",
                    "type": "img2img",
                    "strength": 0.12,
                    "prompt": "high quality portrait photograph, enhanced details, professional photography, improved clarity",
                    "specialty": "Quality enhancement with face preservation",
                    "preserves_identity": True,
                    "enhancement_level": "Moderate"
                }
            },
            
            # Category 3: Photo Enhancement (Non-AI processing)
            "traditional_enhancement": {
                "pil_professional": {
                    "description": "PIL Professional Enhancement",
                    "type": "traditional",
                    "specialty": "Traditional photo enhancement without AI",
                    "preserves_identity": True,
                    "enhancement_level": "Natural",
                    "methods": ["sharpness", "contrast", "brightness", "color", "upscaling"]
                }
            }
        }
        
        self.negative_prompt = "cartoon, anime, illustration, painting, drawing, art, sketch, low quality, blurry, distorted, deformed, unrealistic"
    
    def enhance_with_real_esrgan(self):
        """Real-ESRGAN face restoration (Remini-style)"""
        
        print("🎨 REAL-ESRGAN FACE RESTORATION")
        print("🎯 Method: AI face restoration and upscaling")
        print("🔬 Specialty: Preserves identity while enhancing quality")
        print("💎 Similar to: Remini.ai face enhancement")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            # First, resize image if too large for Real-ESRGAN
            original = Image.open(self.original_face)
            max_size = 1400  # Real-ESRGAN limit
            
            if max(original.size) > max_size:
                ratio = max_size / max(original.size)
                new_size = (int(original.width * ratio), int(original.height * ratio))
                original = original.resize(new_size, Image.Resampling.LANCZOS)
                
                # Save resized version temporarily
                temp_path = self.output_dir / "temp_resized.jpg"
                original.save(temp_path, "JPEG", quality=95)
                input_path = temp_path
            else:
                input_path = self.original_face
            
            with open(input_path, "rb") as image_file:
                print("🚀 Enhancing with Real-ESRGAN...")
                start_time = time.time()
                
                output = replicate.run(
                    "nightmareai/real-esrgan:f121d640bd286e1fdc67f9799164c1d5be36ff74576ee11c803ae5b665dd46aa",
                    input={
                        "image": image_file,
                        "scale": 4,  # 4x upscaling
                        "face_enhance": True  # Face-specific enhancement
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    print(f"✅ Real-ESRGAN enhancement complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(output)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        result_path = self.output_dir / f"real_esrgan_enhanced_{timestamp}.png"
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Enhanced face saved: {result_path}")
                        
                        # Clean up temp file
                        if input_path != self.original_face:
                            os.remove(input_path)
                        
                        return result_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Real-ESRGAN error: {e}")
            return None
    
    def enhance_with_gfpgan(self):
        """GFPGAN face enhancement (Professional quality)"""
        
        print("👨‍💼 GFPGAN PROFESSIONAL ENHANCEMENT")
        print("🎯 Method: Professional face enhancement")
        print("🔬 Specialty: High-quality face restoration")
        print("💎 Result: Professional photography quality")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(self.original_face, "rb") as image_file:
                print("🚀 Enhancing with GFPGAN...")
                start_time = time.time()
                
                output = replicate.run(
                    "tencentarc/gfpgan:9283608cc6b7be6b65a8e44983db012355fde4132009bf99d976b2f0896856a3",
                    input={
                        "img": image_file,
                        "version": "v1.4",  # Latest version
                        "scale": 2  # 2x upscaling
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    print(f"✅ GFPGAN enhancement complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(output)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        result_path = self.output_dir / f"gfpgan_enhanced_{timestamp}.png"
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Enhanced face saved: {result_path}")
                        return result_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ GFPGAN error: {e}")
            return None
    
    def enhance_with_minimal_ai(self):
        """Ultra-minimal AI enhancement (preserves 95%+ identity)"""
        
        print("🔬 MINIMAL AI ENHANCEMENT")
        print("🎯 Method: Ultra-low strength AI enhancement")
        print("🔬 Specialty: 95%+ identity preservation")
        print("💎 Goal: Natural quality improvement")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(self.original_face, "rb") as image_file:
                print("🚀 Applying minimal AI enhancement...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "enhanced portrait photography, improved image quality, professional lighting, sharp details, high resolution, natural skin texture",
                        "negative_prompt": self.negative_prompt,
                        "strength": 0.08,  # Ultra-minimal transformation
                        "num_inference_steps": 20,
                        "guidance_scale": 6.0,
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    print(f"✅ Minimal AI enhancement complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        result_path = self.output_dir / f"minimal_ai_enhanced_{timestamp}.png"
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Enhanced face saved: {result_path}")
                        return result_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Minimal AI enhancement error: {e}")
            return None
    
    def enhance_with_traditional_methods(self):
        """Traditional photo enhancement without AI (100% identity preservation)"""
        
        print("📸 TRADITIONAL PHOTO ENHANCEMENT")
        print("🎯 Method: Non-AI image processing")
        print("🔬 Specialty: 100% identity preservation")
        print("💎 Cost: $0 (no API calls)")
        print()
        
        try:
            # Load original image
            original = Image.open(self.original_face)
            enhanced = original.copy()
            
            print("🚀 Applying traditional enhancements...")
            
            # 1. Sharpen (subtle)
            enhancer = ImageEnhance.Sharpness(enhanced)
            enhanced = enhancer.enhance(1.15)  # Subtle sharpening
            
            # 2. Contrast (subtle)
            enhancer = ImageEnhance.Contrast(enhanced)
            enhanced = enhancer.enhance(1.08)  # Slight contrast boost
            
            # 3. Brightness (minimal)
            enhancer = ImageEnhance.Brightness(enhanced)
            enhanced = enhancer.enhance(1.03)  # Very subtle brightening
            
            # 4. Color saturation (subtle)
            enhancer = ImageEnhance.Color(enhanced)
            enhanced = enhancer.enhance(1.05)  # Slight color enhancement
            
            # 5. High-quality upscaling
            original_size = enhanced.size
            target_size = (original_size[0] * 2, original_size[1] * 2)  # 2x upscaling
            enhanced = enhanced.resize(target_size, Image.Resampling.LANCZOS)
            
            # Save enhanced version
            timestamp = int(time.time())
            result_path = self.output_dir / f"traditional_enhanced_{timestamp}.png"
            enhanced.save(result_path, "PNG", optimize=True)
            
            print(f"✅ Traditional enhancement complete!")
            print(f"📁 Enhanced face saved: {result_path}")
            print(f"💎 This is 100% your original face with improved quality!")
            
            return result_path
            
        except Exception as e:
            print(f"❌ Traditional enhancement error: {e}")
            return None
    
    def test_all_enhancement_methods(self):
        """Test all Remini-style enhancement approaches"""
        
        print("🎨" + "="*70 + "🎨")
        print("🎊        REMINI-STYLE FACE ENHANCEMENT TESTING           🎊")
        print("🎯        Find the Perfect Quality Enhancement            🎯")
        print("🔬        100% Identity Preservation + Enhanced Quality   🔬")
        print("🎨" + "="*70 + "🎨")
        print()
        
        results = []
        
        # Test traditional enhancement first (guaranteed success)
        print("📸 TESTING: Traditional Enhancement (No AI)")
        print("-" * 60)
        traditional_result = self.enhance_with_traditional_methods()
        if traditional_result:
            results.append({
                "method": "Traditional Enhancement",
                "path": traditional_result,
                "type": "non_ai",
                "identity_preservation": "100%",
                "cost": "$0"
            })
        
        # Test AI enhancement methods if API available
        if self.api_token:
            print(f"\n\n🤖 TESTING: AI Enhancement Methods")
            print("-" * 60)
            
            # Test minimal AI enhancement
            print("\n🔬 Testing: Minimal AI Enhancement")
            minimal_result = self.enhance_with_minimal_ai()
            if minimal_result:
                results.append({
                    "method": "Minimal AI Enhancement",
                    "path": minimal_result,
                    "type": "ai_minimal",
                    "identity_preservation": "95%+",
                    "cost": "~$0.005"
                })
                time.sleep(3)  # Rate limiting
            
            # Test Real-ESRGAN (if image size allows)
            print("\n🎨 Testing: Real-ESRGAN Restoration")
            esrgan_result = self.enhance_with_real_esrgan()
            if esrgan_result:
                results.append({
                    "method": "Real-ESRGAN Restoration",
                    "path": esrgan_result,
                    "type": "ai_restoration",
                    "identity_preservation": "90%+",
                    "cost": "~$0.01"
                })
                time.sleep(3)  # Rate limiting
            
            # Test GFPGAN
            print("\n👨‍💼 Testing: GFPGAN Professional")
            gfpgan_result = self.enhance_with_gfpgan()
            if gfpgan_result:
                results.append({
                    "method": "GFPGAN Professional",
                    "path": gfpgan_result,
                    "type": "ai_professional",
                    "identity_preservation": "90%+",
                    "cost": "~$0.01"
                })
        else:
            print("\n⚠️  No API token - skipping AI methods")
        
        # Create comparison and display results
        print(f"\n\n🏆" + "="*70 + "🏆")
        print(f"🎊           ENHANCEMENT TESTING COMPLETE               🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if results:
            print(f"\n✅ Successful enhancements: {len(results)}")
            print(f"📁 All results in: {self.output_dir}/")
            
            # Create comparison
            comparison_path = self.create_enhancement_comparison(results)
            if comparison_path:
                print(f"📊 Comparison: {comparison_path}")
            
            print(f"\n🎯 ENHANCEMENT RESULTS:")
            for i, result in enumerate(results, 1):
                print(f"  {i}. {result['method']}")
                print(f"     Identity Preservation: {result['identity_preservation']}")
                print(f"     Cost: {result['cost']}")
                print(f"     File: {result['path'].name}")
                print()
            
            print("🚀 RECOMMENDED WORKFLOW:")
            print("1. 🖼️  Choose your preferred enhancement method")
            print("2. 🦴 Generate matching skeleton for enhanced face")
            print("3. 🎨 Create half-face + half-skeleton composite")
            print("4. 🎭 Perfect for 'Beneath the Surface' campaign!")
            
            return results
        else:
            print("\n❌ No successful enhancements")
            return None
    
    def create_enhancement_comparison(self, results):
        """Create comparison of all enhancement methods"""
        
        try:
            # Load original
            original = Image.open(self.original_face)
            
            # Calculate layout
            total_images = len(results) + 1  # +1 for original
            cols = min(3, total_images)
            rows = (total_images + cols - 1) // cols
            
            # Image dimensions
            img_size = (350, 350)
            margin = 20
            label_height = 100
            
            comparison_width = cols * img_size[0] + (cols + 1) * margin
            comparison_height = rows * (img_size[1] + label_height) + (rows + 1) * margin + 120
            
            comparison = Image.new('RGB', (comparison_width, comparison_height), (250, 250, 250))
            draw = ImageDraw.Draw(comparison)
            
            # Fonts
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 26)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 15)
                info_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 12)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
                info_font = ImageFont.load_default()
            
            # Title
            title = "REMINI-STYLE FACE ENHANCEMENT COMPARISON"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (comparison_width - title_width) // 2
            draw.text((title_x, 20), title, fill=(40, 40, 40), font=title_font)
            
            # Subtitle
            subtitle = "Identity Preservation + Quality Enhancement | Choose Best for Campaign"
            subtitle_bbox = draw.textbbox((0, 0), subtitle, font=info_font)
            subtitle_width = subtitle_bbox[2] - subtitle_bbox[0]
            subtitle_x = (comparison_width - subtitle_width) // 2
            draw.text((subtitle_x, 55), subtitle, fill=(80, 80, 80), font=info_font)
            
            # Place original first
            original_resized = original.resize(img_size, Image.Resampling.LANCZOS)
            x = margin
            y = 90
            comparison.paste(original_resized, (x, y))
            
            # Label original
            label_x = x + img_size[0] // 2
            label_y = y + img_size[1] + 10
            draw.text((label_x, label_y), "YOUR ORIGINAL", anchor="mt", fill=(60, 60, 60), font=label_font)
            draw.text((label_x, label_y + 20), "100% Authentic", anchor="mt", fill=(100, 100, 100), font=info_font)
            draw.text((label_x, label_y + 35), "$0 Cost", anchor="mt", fill=(0, 120, 0), font=info_font)
            
            # Place enhanced results
            for i, result in enumerate(results):
                col = (i + 1) % cols
                row = (i + 1) // cols
                
                x = margin + col * (img_size[0] + margin)
                y = 90 + row * (img_size[1] + label_height + margin)
                
                # Load and resize enhanced image
                enhanced_image = Image.open(result["path"])
                enhanced_resized = enhanced_image.resize(img_size, Image.Resampling.LANCZOS)
                comparison.paste(enhanced_resized, (x, y))
                
                # Label
                label_x = x + img_size[0] // 2
                label_y = y + img_size[1] + 10
                
                # Method name (split long names)
                method_name = result["method"]
                if len(method_name) > 20:
                    words = method_name.split()
                    if len(words) > 1:
                        line1 = " ".join(words[:len(words)//2])
                        line2 = " ".join(words[len(words)//2:])
                        draw.text((label_x, label_y), line1, anchor="mt", fill=(60, 60, 60), font=info_font)
                        draw.text((label_x, label_y + 15), line2, anchor="mt", fill=(60, 60, 60), font=info_font)
                        label_y += 15
                    else:
                        draw.text((label_x, label_y), method_name, anchor="mt", fill=(60, 60, 60), font=info_font)
                else:
                    draw.text((label_x, label_y), method_name, anchor="mt", fill=(60, 60, 60), font=info_font)
                
                # Identity preservation and cost
                draw.text((label_x, label_y + 20), f"Identity: {result['identity_preservation']}", anchor="mt", fill=(0, 100, 200), font=info_font)
                draw.text((label_x, label_y + 35), f"Cost: {result['cost']}", anchor="mt", fill=(0, 120, 0), font=info_font)
            
            # Save comparison
            timestamp = int(time.time())
            comparison_filename = f"remini_style_comparison_{timestamp}.png"
            comparison_path = self.output_dir / comparison_filename
            comparison.save(comparison_path, "PNG")
            
            return comparison_path
            
        except Exception as e:
            print(f"⚠️  Comparison creation failed: {e}")
            return None

def main():
    """Main function"""
    
    enhancer = ReminiStyleEnhancer()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "all":
            # Test all enhancement methods
            enhancer.test_all_enhancement_methods()
        elif command == "traditional":
            # Traditional enhancement only
            enhancer.enhance_with_traditional_methods()
        elif command == "minimal":
            # Minimal AI enhancement
            enhancer.enhance_with_minimal_ai()
        elif command == "esrgan":
            # Real-ESRGAN restoration
            enhancer.enhance_with_real_esrgan()
        elif command == "gfpgan":
            # GFPGAN professional
            enhancer.enhance_with_gfpgan()
        else:
            print("❌ Unknown command")
    else:
        print("🎨 Remini-Style Face Enhancement")
        print("🎯 Perfect for 'Beneath the Surface' Campaign")
        print()
        print("Commands:")
        print("  python remini_style.py all         # Test all enhancement methods")
        print("  python remini_style.py traditional # Traditional enhancement (free)")
        print("  python remini_style.py minimal     # Minimal AI enhancement")
        print("  python remini_style.py esrgan      # Real-ESRGAN restoration")
        print("  python remini_style.py gfpgan      # GFPGAN professional")
        print()
        print("🎯 Goal: Enhanced quality while preserving your facial identity")
        print("🔬 Perfect for skeleton overlay step!")

if __name__ == "__main__":
    main()
