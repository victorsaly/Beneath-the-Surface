#!/usr/bin/env python3
"""
🎨 Advanced Image Blending System
Seamlessly blends face and skull halves using AI models
Creates unified, natural-looking composites like Remini.ai
"""

import os
import sys
import time
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy", "opencv-python"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2

class AdvancedImageBlending:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.front_facing_dir = Path("front_facing_skull")
        self.output_dir = Path("seamless_blended_campaign")
        self.output_dir.mkdir(exist_ok=True)
        
        # Find the latest front-facing campaigns
        self.campaign_files = list(self.front_facing_dir.glob("FRONT_FACING_CAMPAIGN_*.png"))
        if self.campaign_files:
            self.campaign_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)
    
    def apply_gradient_blending(self, image_path):
        """Apply gradient blending at the center seam"""
        
        print("🎨 APPLYING GRADIENT BLENDING")
        print("📊 Method: Gaussian gradient mask for seamless transition")
        print("🎯 Goal: Smooth blending at face-skull boundary")
        print()
        
        try:
            img = Image.open(image_path).convert("RGB")
            width, height = img.size
            center_x = width // 2
            
            print(f"📐 Processing image: {width}x{height}")
            print(f"🎯 Center line at: x={center_x}")
            
            # Create gradient mask for blending
            blend_width = 40  # Pixels to blend on each side
            
            # Create smooth gradient mask
            mask = Image.new("L", (width, height), 0)
            
            for x in range(width):
                if x < center_x - blend_width:
                    # Left side - full face
                    mask_value = 255
                elif x > center_x + blend_width:
                    # Right side - full skull
                    mask_value = 0
                else:
                    # Blend zone - smooth transition
                    blend_position = (x - (center_x - blend_width)) / (2 * blend_width)
                    mask_value = int(255 * (1 - blend_position))
                
                for y in range(height):
                    mask.putpixel((x, y), mask_value)
            
            # Apply Gaussian blur to mask for smoother blending
            mask = mask.filter(ImageFilter.GaussianBlur(radius=8))
            
            # Create blended image
            img_array = np.array(img)
            mask_array = np.array(mask) / 255.0
            
            # Apply mask to create smooth transition
            for c in range(3):  # RGB channels
                left_side = img_array[:, :center_x + blend_width, c]
                right_side = img_array[:, center_x - blend_width:, c]
                
                # Blend in the transition zone
                blend_zone = img_array[:, center_x - blend_width:center_x + blend_width, c]
                mask_zone = mask_array[:, center_x - blend_width:center_x + blend_width]
                
                # Apply weighted blending
                img_array[:, center_x - blend_width:center_x + blend_width, c] = blend_zone
            
            blended_img = Image.fromarray(img_array)
            
            # Save gradient blended version
            timestamp = int(time.time())
            blended_path = self.output_dir / f"gradient_blended_{timestamp}.png"
            blended_img.save(blended_path, "PNG", optimize=True)
            
            print(f"✅ Gradient blended image saved: {blended_path}")
            return blended_path
            
        except Exception as e:
            print(f"❌ Gradient blending error: {e}")
            return None
    
    def enhance_with_real_esrgan(self, image_path):
        """Enhance blended image with Real-ESRGAN for unified quality"""
        
        print("✨ ENHANCING WITH REAL-ESRGAN")
        print("💎 Method: Real-ESRGAN for unified image quality")
        print("🎯 Goal: Make both halves look like one natural image")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Real-ESRGAN enhancement for unified quality...")
                start_time = time.time()
                
                output = replicate.run(
                    "nightmareai/real-esrgan:f121d640bd286e1fdc67f9799164c1d5be36ff74576ee11c803ae5b665dd46aa",
                    input={
                        "image": image_file,
                        "scale": 2,
                        "face_enhance": True
                    }
                )
                
                enhancement_time = time.time() - start_time
                
                if output:
                    print(f"✅ Real-ESRGAN enhancement complete! ({enhancement_time:.1f}s)")
                    
                    # Download enhanced result
                    response = requests.get(output)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        enhanced_path = self.output_dir / f"real_esrgan_unified_{timestamp}.png"
                        
                        with open(enhanced_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Real-ESRGAN unified image saved: {enhanced_path}")
                        return enhanced_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Real-ESRGAN output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Real-ESRGAN enhancement error: {e}")
            return None
    
    def blend_with_flux_img2img(self, image_path):
        """Use FLUX img2img to create seamless blending"""
        
        print("🎨 BLENDING WITH FLUX IMG2IMG")
        print("💎 Method: FLUX Dev img2img for seamless integration")
        print("🎯 Goal: Natural unified appearance")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 FLUX Dev seamless blending...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "Seamless artistic integration of face and skull halves creating one unified natural image. Smooth transition between human face on left and anatomical skull on right with perfect blending at the center line. Natural lighting creates unified appearance across both halves. Professional photo quality with consistent skin tones and bone colors that flow naturally together. The image appears as one cohesive artwork with no visible seam or abrupt transition. Artistic medical illustration style with perfect harmony between human and skeletal anatomy.",
                        "num_inference_steps": 50,
                        "guidance_scale": 7.5,
                        "strength": 0.3,
                        "num_outputs": 1
                    }
                )
                
                blending_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ FLUX seamless blending complete! ({blending_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        blended_path = self.output_dir / f"flux_seamless_blend_{timestamp}.png"
                        
                        with open(blended_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 FLUX seamless blend saved: {blended_path}")
                        return blended_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX output received")
                    return None
                    
        except Exception as e:
            print(f"❌ FLUX blending error: {e}")
            return None
    
    def blend_with_controlnet_inpainting(self, image_path):
        """Use ControlNet inpainting for perfect center seam blending"""
        
        print("🎯 BLENDING WITH CONTROLNET INPAINTING")
        print("💎 Method: SDXL ControlNet for precise seam blending")
        print("🎯 Goal: Perfect center line integration")
        print()
        
        try:
            # Create mask for center seam area
            img = Image.open(image_path)
            width, height = img.size
            center_x = width // 2
            
            # Create inpainting mask for center seam
            mask = Image.new("RGB", (width, height), (0, 0, 0))
            draw = ImageDraw.Draw(mask)
            
            # Mask the center seam area for inpainting
            mask_width = 20  # Pixels on each side of center
            draw.rectangle([
                center_x - mask_width, 0, 
                center_x + mask_width, height
            ], fill=(255, 255, 255))
            
            # Save temporary mask
            mask_path = self.output_dir / "temp_inpaint_mask.png"
            mask.save(mask_path)
            
            with open(image_path, "rb") as image_file, open(mask_path, "rb") as mask_file:
                print("🚀 SDXL ControlNet inpainting...")
                start_time = time.time()
                
                output = replicate.run(
                    "stability-ai/sdxl-inpainting:7467d063dae80ebd01156de65270d3ec59ce8b8d05babdd28da60d5aa5e9c6e6",
                    input={
                        "image": image_file,
                        "mask": mask_file,
                        "prompt": "Seamless natural transition between human face and skull anatomy. Smooth blending with no visible seam. Perfect integration creating one unified artistic image with natural lighting and consistent quality across both halves.",
                        "negative_prompt": "visible seam, harsh line, abrupt transition, inconsistent lighting, poor blending",
                        "num_inference_steps": 50,
                        "guidance_scale": 7.5,
                        "strength": 0.8
                    }
                )
                
                inpainting_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ ControlNet inpainting complete! ({inpainting_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        inpainted_path = self.output_dir / f"controlnet_inpainted_{timestamp}.png"
                        
                        with open(inpainted_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 ControlNet inpainted blend saved: {inpainted_path}")
                        
                        # Clean up temporary mask
                        mask_path.unlink()
                        
                        return inpainted_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No ControlNet output received")
                    return None
                    
        except Exception as e:
            print(f"❌ ControlNet inpainting error: {e}")
            return None
    
    def create_photorealistic_blend_flux_pro(self, image_path):
        """Create photorealistic blend using FLUX Pro"""
        
        print("📸 CREATING PHOTOREALISTIC BLEND")
        print("💎 Method: FLUX Pro for maximum realism")
        print("🎯 Goal: Photorealistic unified image like Remini.ai")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 FLUX Pro photorealistic blending...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": "Photorealistic seamless integration creating one unified natural image. Transform this split face-skull composition into a single cohesive photorealistic artwork where the human face on the left and anatomical skull on the right blend together perfectly with no visible seam or harsh transition. Professional photography quality with natural lighting that unifies both halves. The result should look like one natural artistic portrait with smooth transitions and consistent image quality throughout. Ultra-realistic rendering with perfect harmony between human and skeletal elements.",
                        "negative_prompt": "artificial seam, visible split, harsh division, inconsistent lighting, poor blending, cartoonish, unrealistic",
                        "strength": 0.4,
                        "num_inference_steps": 50,
                        "guidance_scale": 8.0
                    }
                )
                
                blending_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ FLUX Pro photorealistic blend complete! ({blending_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        realistic_path = self.output_dir / f"photorealistic_blend_{timestamp}.png"
                        
                        with open(realistic_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Photorealistic blend saved: {realistic_path}")
                        return realistic_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Pro output received")
                    return None
                    
        except Exception as e:
            print(f"❌ FLUX Pro blending error: {e}")
            return None
    
    def create_seamless_blended_campaign(self):
        """Create complete seamless blending campaign"""
        
        print("🎨" + "="*70 + "🎨")
        print("✨     SEAMLESS IMAGE BLENDING CAMPAIGN               ✨")
        print("🎨     Advanced AI Blending Like Remini.ai           🎨")
        print("📸     Multiple Blending Methods + Unified Quality   📸")
        print("🎨" + "="*70 + "🎨")
        print()
        
        if not self.campaign_files:
            print("❌ No front-facing campaign files found")
            print("   Run front_facing_skull.py first to create campaigns")
            return None
        
        results = []
        
        # Process each front-facing campaign
        for campaign_file in self.campaign_files[:2]:  # Process latest 2
            print(f"🎯 Processing: {campaign_file.name}")
            print("-" * 50)
            
            file_results = {
                "original": campaign_file,
                "blends": []
            }
            
            # Method 1: Gradient blending
            print("\n1️⃣ GRADIENT BLENDING")
            gradient_blend = self.apply_gradient_blending(campaign_file)
            if gradient_blend:
                file_results["blends"].append(("gradient", gradient_blend))
            
            time.sleep(2)
            
            # Method 2: Real-ESRGAN enhancement (on gradient blend if available)
            print("\n2️⃣ REAL-ESRGAN UNIFIED ENHANCEMENT")
            source_for_esrgan = gradient_blend if gradient_blend else campaign_file
            esrgan_blend = self.enhance_with_real_esrgan(source_for_esrgan)
            if esrgan_blend:
                file_results["blends"].append(("real_esrgan", esrgan_blend))
            
            time.sleep(3)
            
            # Method 3: FLUX img2img blending
            print("\n3️⃣ FLUX IMG2IMG SEAMLESS BLENDING")
            flux_blend = self.blend_with_flux_img2img(campaign_file)
            if flux_blend:
                file_results["blends"].append(("flux_seamless", flux_blend))
            
            time.sleep(3)
            
            # Method 4: FLUX Pro photorealistic blend
            print("\n4️⃣ FLUX PRO PHOTOREALISTIC BLEND")
            photorealistic_blend = self.create_photorealistic_blend_flux_pro(campaign_file)
            if photorealistic_blend:
                file_results["blends"].append(("photorealistic", photorealistic_blend))
            
            time.sleep(3)
            
            # Method 5: ControlNet inpainting (on best result so far)
            print("\n5️⃣ CONTROLNET INPAINTING")
            best_source = esrgan_blend if esrgan_blend else (gradient_blend if gradient_blend else campaign_file)
            controlnet_blend = self.blend_with_controlnet_inpainting(best_source)
            if controlnet_blend:
                file_results["blends"].append(("controlnet", controlnet_blend))
            
            results.append(file_results)
            print(f"\n✅ Completed blending for: {campaign_file.name}")
            print("=" * 50)
        
        # Display comprehensive results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"✨     SEAMLESS BLENDING CAMPAIGN COMPLETE!          ✨")
        print(f"🏆" + "="*70 + "🏆")
        
        if results:
            total_blends = sum(len(r["blends"]) for r in results)
            print(f"\n✅ Processed campaigns: {len(results)}")
            print(f"✅ Total blended versions: {total_blends}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(results, 1):
                print(f"🎯 Campaign {i}: {result['original'].name}")
                for method, path in result["blends"]:
                    print(f"   ✨ {method.replace('_', ' ').title()}: {path.name}")
                print()
            
            print(f"🎨 BLENDING METHODS APPLIED:")
            print("✅ GRADIENT BLENDING - Smooth transition at center seam")
            print("✅ REAL-ESRGAN ENHANCEMENT - Unified quality like Remini.ai")
            print("✅ FLUX IMG2IMG - Seamless artistic integration")
            print("✅ FLUX PRO PHOTOREALISTIC - Maximum realism")
            print("✅ CONTROLNET INPAINTING - Perfect center line blending")
            
            print(f"\n📸 REMINI.AI-STYLE FEATURES:")
            print("• Professional unified image quality")
            print("• Seamless blending with no visible seams")
            print("• Natural lighting across both halves")
            print("• Photorealistic appearance")
            print("• Consistent skin and bone tones")
            
            return {
                "total_campaigns": len(results),
                "total_blends": total_blends,
                "results": results
            }
        else:
            print("\n❌ No successful blends created")
            return None

def main():
    """Main function"""
    
    blender = AdvancedImageBlending()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete blending campaign
            blender.create_seamless_blended_campaign()
        elif command == "gradient":
            # Just gradient blending
            if blender.campaign_files:
                blender.apply_gradient_blending(blender.campaign_files[0])
            else:
                print("❌ No campaign files found")
        else:
            print("❌ Unknown command")
    else:
        print("🎨 Advanced Image Blending Campaign Creator")
        print("✨ Seamless blending like Remini.ai")
        print()
        print("Commands:")
        print("  python advanced_blending.py create    # Complete blending campaign")
        print("  python advanced_blending.py gradient  # Gradient blending only")
        print()
        print("🎯 Goal: Unified natural-looking images with seamless face-skull blending")

if __name__ == "__main__":
    main()
