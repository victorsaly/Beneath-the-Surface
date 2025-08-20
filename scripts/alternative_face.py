#!/usr/bin/env python3
"""
🔄 Alternative Face Approaches
Different techniques for maintaining facial identity
1. Face ID preservation models
2. Direct image processing (no AI transformation)
3. Face embedding techniques
4. Copy-paste enhancement methods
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
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

class AlternativeFaceApproaches:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.original_face = "../assets/faces/Image.jpeg"
        self.output_dir = Path("../outputs/archives/\1")
        self.output_dir.mkdir(exist_ok=True)
        
        # ALTERNATIVE APPROACHES
        self.approaches = {
            # Approach 1: Face ID preservation models
            "face_id_preservation": {
                "id": "tencentarc/photomaker:ddfc2b08d209f9fa8c1eca692712918bd449f695dabb4a958da31802a9570fe4",
                "description": "PhotoMaker - ID preservation",
                "type": "id_preservation",
                "specialty": "Maintains exact facial identity"
            },
            
            # Approach 2: InstantID (face identity preservation)
            "instant_id": {
                "id": "instantx/instantid:1ad8a088fb2b25a686ca5e037bbf6d5f93ae24062ef7b2f5e8b6b16b89b88f98",
                "description": "InstantID - Identity transfer",
                "type": "identity_transfer", 
                "specialty": "Transfers exact face to new context"
            },
            
            # Approach 3: FaceSwap specific models
            "face_swap_advanced": {
                "id": "yan-ops/face_swap:d5900f9ebed33e7ae6f4a83bc2ea0e7c73e2e23b7b5dbef20c623b0de25b5084",
                "description": "Advanced Face Swap",
                "type": "face_swap",
                "specialty": "Swaps faces while maintaining identity"
            },
            
            # Approach 4: IP-Adapter Face ID
            "ip_adapter_face": {
                "id": "zsxkib/ip-adapter-face-id:83e0b097197e5a1a8a7d1c5a0ce7c5eff7e48e07e6930bb5528e20ddb01b3be1",
                "description": "IP-Adapter Face ID",
                "type": "face_adapter",
                "specialty": "Adapts face features with high fidelity"
            }
        }
        
        # NON-AI ALTERNATIVES (Direct image processing)
        self.non_ai_approaches = {
            "direct_enhancement": "Enhance original directly with PIL",
            "manual_editing": "Manual photo editing techniques",
            "copy_original": "Use original directly without modification"
        }
    
    def test_face_id_preservation(self, model_key):
        """Test face ID preservation models"""
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        model_config = self.approaches[model_key]
        
        print(f"🔄 TESTING: {model_config['description']}")
        print(f"🎯 Type: {model_config['type']}")
        print(f"🔬 Specialty: {model_config['specialty']}")
        print(f"📸 Method: Identity preservation focused")
        print()
        
        try:
            with open(self.original_face, "rb") as image_file:
                print("🚀 Processing with identity preservation...")
                
                start_time = time.time()
                
                if model_config["type"] == "id_preservation":
                    # PhotoMaker approach
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "input_image": image_file,
                            "prompt": "professional headshot portrait, high quality photograph, natural lighting",
                            "negative_prompt": "artistic style, cartoon, anime, unrealistic",
                            "num_steps": 20,
                            "style_strength_ratio": 15,  # Lower = more original face
                            "num_outputs": 1
                        }
                    )
                
                elif model_config["type"] == "identity_transfer":
                    # InstantID approach
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "image": image_file,
                            "prompt": "professional portrait photograph, natural lighting, high quality",
                            "negative_prompt": "cartoon, anime, artistic style, unrealistic",
                            "ip_adapter_scale": 0.8,  # High fidelity to original
                            "controlnet_conditioning_scale": 0.8
                        }
                    )
                
                elif model_config["type"] == "face_swap":
                    # Face swap (use same image as source and target)
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "source_image": image_file,
                            "target_image": image_file  # Same image
                        }
                    )
                
                elif model_config["type"] == "face_adapter":
                    # IP-Adapter Face ID
                    output = replicate.run(
                        model_config["id"],
                        input={
                            "face_image": image_file,
                            "prompt": "professional headshot, natural lighting, high quality portrait",
                            "negative_prompt": "cartoon, anime, artistic, unrealistic",
                            "ip_adapter_scale": 0.9  # High face similarity
                        }
                    )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Identity preservation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        result_filename = f"face_id_preserved_{model_key}_{timestamp}.png"
                        result_path = self.output_dir / result_filename
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Result saved: {result_path}")
                        
                        # Create comparison
                        comparison_path = self.create_id_comparison(result_path, model_key, generation_time)
                        print(f"📊 Comparison: {comparison_path}")
                        
                        return result_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def test_direct_enhancement(self):
        """Test direct image enhancement without AI"""
        
        print("🖼️  TESTING: Direct Image Enhancement (No AI)")
        print("🎯 Method: Pure image processing")
        print("🔬 Goal: 100% original face with enhanced quality")
        print("💰 Cost: $0 (no API calls)")
        print()
        
        try:
            # Load original image
            original = Image.open(self.original_face)
            
            print("🚀 Enhancing image directly...")
            
            # Apply various enhancements
            enhanced = original.copy()
            
            # 1. Sharpen
            enhancer = ImageEnhance.Sharpness(enhanced)
            enhanced = enhancer.enhance(1.2)
            
            # 2. Contrast
            enhancer = ImageEnhance.Contrast(enhanced)
            enhanced = enhancer.enhance(1.1)
            
            # 3. Brightness
            enhancer = ImageEnhance.Brightness(enhanced)
            enhanced = enhancer.enhance(1.05)
            
            # 4. Color
            enhancer = ImageEnhance.Color(enhanced)
            enhanced = enhancer.enhance(1.1)
            
            # 5. Resize to higher resolution
            enhanced = enhanced.resize((1024, 1024), Image.Resampling.LANCZOS)
            
            # 6. Apply unsharp mask filter
            enhanced = enhanced.filter(ImageFilter.UnsharpMask(radius=1, percent=120, threshold=3))
            
            # Save enhanced version
            timestamp = int(time.time())
            enhanced_path = self.output_dir / f"direct_enhanced_{timestamp}.png"
            enhanced.save(enhanced_path, "PNG")
            
            print(f"✅ Direct enhancement complete!")
            print(f"📁 Enhanced result: {enhanced_path}")
            print(f"💎 This is 100% your original face with better quality!")
            
            # Create comparison
            comparison_path = self.create_direct_enhancement_comparison(enhanced_path)
            print(f"📊 Comparison: {comparison_path}")
            
            return enhanced_path
            
        except Exception as e:
            print(f"❌ Enhancement error: {e}")
            return None
    
    def test_copy_original_approach(self):
        """Test using the original image directly"""
        
        print("📸 TESTING: Use Original Directly")
        print("🎯 Method: Copy original without any modification")
        print("🔬 Goal: 100% authentic original face")
        print("💰 Cost: $0 (no processing)")
        print()
        
        try:
            # Simply copy the original
            original = Image.open(self.original_face)
            
            # Resize to standard campaign size
            campaign_size = (1024, 1024)
            original_resized = original.resize(campaign_size, Image.Resampling.LANCZOS)
            
            # Save as campaign-ready
            timestamp = int(time.time())
            original_path = self.output_dir / f"original_unchanged_{timestamp}.png"
            original_resized.save(original_path, "PNG")
            
            print(f"✅ Original copied!")
            print(f"📁 Campaign-ready original: {original_path}")
            print(f"💎 This is your exact authentic face!")
            
            return original_path
            
        except Exception as e:
            print(f"❌ Copy error: {e}")
            return None
    
    def create_id_comparison(self, result_path, model_key, generation_time):
        """Create identity preservation comparison"""
        
        try:
            # Load images
            original = Image.open(self.original_face)
            result = Image.open(result_path)
            
            # Create comparison
            size = (450, 450)
            original_resized = original.resize(size, Image.Resampling.LANCZOS)
            result_resized = result.resize(size, Image.Resampling.LANCZOS)
            
            comparison_width = size[0] * 2 + 60
            comparison_height = size[1] + 180
            comparison = Image.new('RGB', (comparison_width, comparison_height), (250, 250, 250))
            
            # Paste images
            comparison.paste(original_resized, (0, 60))
            comparison.paste(result_resized, (size[0] + 60, 60))
            
            # Add info
            draw = ImageDraw.Draw(comparison)
            
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 24)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
                info_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
                info_font = ImageFont.load_default()
            
            # Title
            title = "FACE IDENTITY PRESERVATION TEST"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (comparison_width - title_width) // 2
            draw.text((title_x, 15), title, fill=(60, 60, 60), font=title_font)
            
            # Labels
            draw.text((size[0]//2, 520), "YOUR ORIGINAL", anchor="mm", fill=(80, 80, 80), font=label_font)
            draw.text((size[0] + 30 + size[0]//2, 520), "ID PRESERVED", anchor="mm", fill=(80, 80, 80), font=label_font)
            
            # Model info
            model_config = self.approaches[model_key]
            info_lines = [
                f"Method: {model_config['description']}",
                f"Type: {model_config['type']} | Specialty: {model_config['specialty']}",
                f"Generation Time: {generation_time:.1f}s | Focus: Exact identity preservation"
            ]
            
            for i, line in enumerate(info_lines):
                line_bbox = draw.textbbox((0, 0), line, font=info_font)
                line_width = line_bbox[2] - line_bbox[0]
                line_x = (comparison_width - line_width) // 2
                draw.text((line_x, 550 + i * 18), line, fill=(100, 100, 100), font=info_font)
            
            # Save comparison
            timestamp = int(time.time())
            comparison_filename = f"id_preservation_comparison_{model_key}_{timestamp}.png"
            comparison_path = self.output_dir / comparison_filename
            comparison.save(comparison_path, "PNG")
            
            return comparison_path
            
        except Exception as e:
            print(f"⚠️  Comparison creation failed: {e}")
            return None
    
    def create_direct_enhancement_comparison(self, enhanced_path):
        """Create direct enhancement comparison"""
        
        try:
            # Load images
            original = Image.open(self.original_face)
            enhanced = Image.open(enhanced_path)
            
            # Create comparison
            size = (400, 400)
            original_resized = original.resize(size, Image.Resampling.LANCZOS)
            enhanced_resized = enhanced.resize(size, Image.Resampling.LANCZOS)
            
            comparison_width = size[0] * 2 + 80
            comparison_height = size[1] + 150
            comparison = Image.new('RGB', (comparison_width, comparison_height), (248, 248, 248))
            
            # Paste images
            comparison.paste(original_resized, (0, 60))
            comparison.paste(enhanced_resized, (size[0] + 80, 60))
            
            # Add info
            draw = ImageDraw.Draw(comparison)
            
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 22)
                label_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
                info_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
            except:
                title_font = ImageFont.load_default()
                label_font = ImageFont.load_default()
                info_font = ImageFont.load_default()
            
            # Title
            title = "DIRECT ENHANCEMENT - 100% ORIGINAL"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (comparison_width - title_width) // 2
            draw.text((title_x, 15), title, fill=(60, 60, 60), font=title_font)
            
            # Labels
            draw.text((size[0]//2, 470), "ORIGINAL", anchor="mm", fill=(80, 80, 80), font=label_font)
            draw.text((size[0] + 40 + size[0]//2, 470), "ENHANCED", anchor="mm", fill=(80, 80, 80), font=label_font)
            
            # Info
            info_lines = [
                "Method: Direct image processing (No AI)",
                "Changes: Sharpness, contrast, brightness, color enhancement",
                "Face: 100% identical | Quality: Enhanced | Cost: $0"
            ]
            
            for i, line in enumerate(info_lines):
                line_bbox = draw.textbbox((0, 0), line, font=info_font)
                line_width = line_bbox[2] - line_bbox[0]
                line_x = (comparison_width - line_width) // 2
                draw.text((line_x, 500 + i * 18), line, fill=(100, 100, 100), font=info_font)
            
            # Save comparison
            timestamp = int(time.time())
            comparison_filename = f"direct_enhancement_comparison_{timestamp}.png"
            comparison_path = self.output_dir / comparison_filename
            comparison.save(comparison_path, "PNG")
            
            return comparison_path
            
        except Exception as e:
            print(f"⚠️  Comparison creation failed: {e}")
            return None
    
    def test_all_alternative_approaches(self):
        """Test all alternative approaches"""
        
        print("🔄" + "="*70 + "🔄")
        print("🎯        ALTERNATIVE FACE APPROACHES TESTING         🎯")
        print("🔬        Different methods for face preservation     🔬")
        print("🔄" + "="*70 + "🔄")
        print()
        
        results = []
        
        # Test non-AI approaches first (free and guaranteed)
        print("🖼️  TESTING NON-AI APPROACHES (Free & 100% Original)")
        print("-" * 60)
        
        # Direct enhancement
        print("\n1. Direct Enhancement (No AI)")
        enhanced_result = self.test_direct_enhancement()
        if enhanced_result:
            results.append(("Direct Enhancement", enhanced_result, "100% original + enhanced quality"))
        
        # Copy original
        print("\n2. Original Unchanged")
        original_result = self.test_copy_original_approach()
        if original_result:
            results.append(("Original Unchanged", original_result, "100% authentic original"))
        
        # Test AI-based identity preservation (if API available)
        if self.api_token:
            print(f"\n\n🤖 TESTING AI IDENTITY PRESERVATION METHODS")
            print("-" * 60)
            
            for model_key in ["face_swap_advanced"]:  # Test one reliable model
                print(f"\n🧪 Testing: {model_key}")
                result = self.test_face_id_preservation(model_key)
                if result:
                    model_config = self.approaches[model_key]
                    results.append((model_config["description"], result, model_config["specialty"]))
                    print("✅ Success!")
                else:
                    print("❌ Failed")
                
                time.sleep(3)  # Rate limiting
        else:
            print("\n⚠️  No API token - skipping AI methods")
        
        # Display results
        print("\n\n🏆" + "="*70 + "🏆")
        print("🎊              ALTERNATIVE APPROACHES RESULTS              🎊")
        print("🏆" + "="*70 + "🏆")
        
        if results:
            print(f"\n✅ Successful approaches: {len(results)}")
            print(f"📁 All results in: {self.output_dir}/")
            print()
            
            print("🎯 AVAILABLE FACE OPTIONS:")
            for i, (method, result_path, description) in enumerate(results, 1):
                print(f"  {i}. {method}")
                print(f"     File: {result_path.name}")
                print(f"     Quality: {description}")
                print()
            
            print("🚀 RECOMMENDATIONS:")
            print("1. 🖼️  Direct Enhancement - Best balance of quality and authenticity")
            print("2. 📸 Original Unchanged - Most authentic (100% your real face)")
            print("3. 🤖 AI Methods - If you want slight variations")
            print()
            print("💫 All options maintain your facial identity!")
            print("🎨 Perfect for 'Different faces, same foundation' campaign")
            
            return results
        else:
            print("\n❌ No successful results")
            return None

def main():
    """Main function"""
    
    system = AlternativeFaceApproaches()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "test":
            # Test all approaches
            system.test_all_alternative_approaches()
        elif command == "enhance":
            # Direct enhancement only
            system.test_direct_enhancement()
        elif command == "original":
            # Use original unchanged
            system.test_copy_original_approach()
        elif command == "faceswap":
            # Test face swap
            system.test_face_id_preservation("face_swap_advanced")
        else:
            print("❌ Unknown command")
    else:
        print("🔄 Alternative Face Approaches")
        print("🎯 Different methods for maintaining facial identity")
        print()
        print("Commands:")
        print("  python alternative_face.py test      # Test all approaches")
        print("  python alternative_face.py enhance   # Direct enhancement (free)")
        print("  python alternative_face.py original  # Use original unchanged (free)")
        print("  python alternative_face.py faceswap  # Test AI face swap")
        print()
        print("🎯 Goal: Find the best way to preserve your exact face")
        print("💫 Options: Free direct processing or AI identity preservation")

if __name__ == "__main__":
    main()
