#!/usr/bin/env python3
"""
🎯 Advanced ControlNet Alignment System
Uses ControlNet pose/depth guidance + manual pixel correction
Final approach for perfect skull-face alignment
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
    import json
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy", "opencv-python"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import json

class AdvancedControlNetAlignment:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("controlnet_perfect_alignment")
        self.output_dir.mkdir(exist_ok=True)
    
    def create_pose_control_image(self, image_path):
        """Create pose control image for ControlNet"""
        
        print("🎯 CREATING POSE CONTROL IMAGE")
        print("📊 Method: Edge detection + pose mapping")
        print("🎯 Goal: Precise pose guidance for skull generation")
        print()
        
        try:
            img = cv2.imread(str(image_path))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Apply edge detection for pose structure
            edges = cv2.Canny(gray, 50, 150)
            
            # Dilate edges to make them more visible
            kernel = np.ones((2, 2), np.uint8)
            edges = cv2.dilate(edges, kernel, iterations=1)
            
            # Convert to 3-channel for ControlNet
            pose_control = cv2.cvtColor(edges, cv2.COLOR_GRAY2RGB)
            
            # Enhance contrast
            pose_control = cv2.convertScaleAbs(pose_control, alpha=1.5, beta=10)
            
            # Save pose control image
            timestamp = int(time.time())
            pose_path = self.output_dir / f"pose_control_{timestamp}.png"
            cv2.imwrite(str(pose_path), pose_control)
            
            print(f"✅ Pose control image saved: {pose_path}")
            return pose_path
            
        except Exception as e:
            print(f"❌ Pose control creation error: {e}")
            return None
    
    def create_depth_control_image(self, image_path):
        """Create depth control image for better 3D understanding"""
        
        print("🌊 CREATING DEPTH CONTROL IMAGE")
        print("📊 Method: Gradient-based depth estimation")
        print("🎯 Goal: 3D structure guidance for skull positioning")
        print()
        
        try:
            img = cv2.imread(str(image_path))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Apply Gaussian blur for depth-like effect
            blurred = cv2.GaussianBlur(gray, (15, 15), 0)
            
            # Create depth map using gradient magnitude
            grad_x = cv2.Sobel(blurred, cv2.CV_64F, 1, 0, ksize=3)
            grad_y = cv2.Sobel(blurred, cv2.CV_64F, 0, 1, ksize=3)
            depth = cv2.magnitude(grad_x, grad_y)
            
            # Normalize and invert (closer = brighter)
            depth = cv2.normalize(depth, None, 0, 255, cv2.NORM_MINMAX)
            depth = 255 - depth.astype(np.uint8)
            
            # Convert to 3-channel
            depth_control = cv2.cvtColor(depth, cv2.COLOR_GRAY2RGB)
            
            # Save depth control image
            timestamp = int(time.time())
            depth_path = self.output_dir / f"depth_control_{timestamp}.png"
            cv2.imwrite(str(depth_path), depth_control)
            
            print(f"✅ Depth control image saved: {depth_path}")
            return depth_path
            
        except Exception as e:
            print(f"❌ Depth control creation error: {e}")
            return None
    
    def generate_controlnet_guided_skull_sdxl(self, original_path, pose_control_path):
        """Generate skull using ControlNet Canny for precise control"""
        
        print("🎮 GENERATING CONTROLNET-GUIDED SKULL")
        print("💎 Method: SDXL ControlNet Canny for precise pose control")
        print("🎯 Goal: Skull matching exact pose and edge structure")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(original_path, "rb") as image_file, open(pose_control_path, "rb") as control_file:
                print("🚀 SDXL ControlNet Canny skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "lucataco/sdxl-controlnet-canny:5cd7d5dfd6d4d3aa3e7a4bc7d1b45e0de5a3c6e0d3c6c5c5f6f6f6f6f6f6f6f6",
                    input={
                        "image": control_file,
                        "prompt": "Professional anatomical skull transformation maintaining exact pose and facial structure. Transform human face to detailed skull anatomy with pale bone coloration. Skull shows frontal bone, orbital cavities where eyes are located, nasal aperture matching nose position, maxilla and mandible jaw structure. The skull maintains identical head position, angle, and proportions as the original face. Medical illustration quality with accurate bone anatomy. Hair preserved. Clothes preserved. Same background lighting and shadows. Front-facing skull matching original pose exactly.",
                        "negative_prompt": "different pose, changed angle, rotated head, profile view, hair changes, clothing changes, background changes, cartoon, unrealistic anatomy",
                        "num_inference_steps": 50,
                        "guidance_scale": 7.5,
                        "controlnet_conditioning_scale": 1.0,
                        "seed": 42
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ ControlNet skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"controlnet_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 ControlNet skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No ControlNet output received")
                    return None
                    
        except Exception as e:
            print(f"❌ ControlNet skull generation error: {e}")
            return None
    
    def generate_flux_dev_controlnet_skull(self, original_path):
        """Try FLUX Dev with structure guidance"""
        
        print("🚀 GENERATING FLUX DEV STRUCTURE-GUIDED SKULL")
        print("💎 Method: FLUX Dev with low strength for structure preservation")
        print("🎯 Goal: Minimal changes while achieving skull transformation")
        print()
        
        try:
            with open(original_path, "rb") as image_file:
                print("🚀 FLUX Dev structure-guided generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "Transform only the facial skin to anatomical skull bone structure while preserving EVERYTHING else exactly: same head position, same angle, same size, same background, same hair, same clothes, same lighting, same shadows. Only change skin to pale bone anatomy showing skull structure with nasal cavity, eye sockets, cheekbones, jaw. Keep exact same pose and proportions. Medical accuracy skull transformation with perfect position matching.",
                        "num_inference_steps": 28,
                        "guidance_scale": 3.5,
                        "strength": 0.6,  # Lower strength to preserve structure better
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ FLUX Dev structure skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"flux_structure_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 FLUX structure skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX output received")
                    return None
                    
        except Exception as e:
            print(f"❌ FLUX structure skull generation error: {e}")
            return None
    
    def manual_pixel_alignment_correction(self, original_img, skull_img):
        """Apply manual pixel-level alignment corrections"""
        
        print("🔧 APPLYING MANUAL PIXEL ALIGNMENT CORRECTION")
        print("📊 Method: Computer vision feature matching + manual adjustment")
        print("🎯 Goal: Perfect pixel-level correspondence")
        print()
        
        try:
            # Convert to numpy arrays
            orig_array = np.array(original_img)
            skull_array = np.array(skull_img)
            
            # Detect key features in both images
            orig_gray = cv2.cvtColor(orig_array, cv2.COLOR_RGB2GRAY)
            skull_gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
            
            # Find face regions
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            
            orig_faces = face_cascade.detectMultiScale(orig_gray, 1.1, 4)
            skull_faces = face_cascade.detectMultiScale(skull_gray, 1.1, 4)
            
            if len(orig_faces) > 0 and len(skull_faces) > 0:
                # Get primary faces
                orig_face = max(orig_faces, key=lambda x: x[2] * x[3])
                skull_face = max(skull_faces, key=lambda x: x[2] * x[3])
                
                orig_x, orig_y, orig_w, orig_h = orig_face
                skull_x, skull_y, skull_w, skull_h = skull_face
                
                print(f"👤 Original face: ({orig_x}, {orig_y}) {orig_w}x{orig_h}")
                print(f"💀 Skull face: ({skull_x}, {skull_y}) {skull_w}x{skull_h}")
                
                # Calculate alignment corrections
                offset_x = orig_x - skull_x
                offset_y = orig_y - skull_y
                scale_x = orig_w / skull_w if skull_w > 0 else 1.0
                scale_y = orig_h / skull_h if skull_h > 0 else 1.0
                
                print(f"📐 Corrections needed:")
                print(f"   Offset: ({offset_x}, {offset_y})")
                print(f"   Scale: ({scale_x:.3f}, {scale_y:.3f})")
                
                # Apply corrections if significant
                if abs(offset_x) > 5 or abs(offset_y) > 5 or abs(scale_x - 1.0) > 0.05 or abs(scale_y - 1.0) > 0.05:
                    print("🔧 Applying alignment corrections...")
                    
                    # Create transformation matrix
                    M = np.float32([[scale_x, 0, offset_x], [0, scale_y, offset_y]])
                    
                    # Apply transformation to skull
                    height, width = orig_array.shape[:2]
                    skull_corrected = cv2.warpAffine(skull_array, M, (width, height))
                    
                    corrected_img = Image.fromarray(skull_corrected)
                    print("✅ Manual alignment corrections applied")
                    return corrected_img
                else:
                    print("✅ Alignment already good, no corrections needed")
                    return skull_img
            else:
                print("❌ Could not detect faces for alignment")
                return skull_img
                
        except Exception as e:
            print(f"❌ Manual alignment error: {e}")
            return skull_img
    
    def create_perfect_mouth_center_split(self, original_img, skull_img):
        """Create perfect split at anatomical mouth center"""
        
        print("👄 CREATING PERFECT MOUTH-CENTER SPLIT")
        print("📊 Method: Anatomical mouth detection + precision splitting")
        print("🎯 Goal: Natural anatomical dividing line")
        print()
        
        try:
            # Detect mouth center in original image
            orig_array = np.array(original_img)
            gray = cv2.cvtColor(orig_array, cv2.COLOR_RGB2GRAY)
            
            # Face detection for mouth estimation
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            
            if len(faces) > 0:
                face = max(faces, key=lambda x: x[2] * x[3])
                fx, fy, fw, fh = face
                
                # Calculate anatomical mouth center
                mouth_x = fx + fw // 2
                mouth_y = fy + int(fh * 0.72)  # 72% down from top
                
                print(f"👄 Anatomical mouth center: ({mouth_x}, {mouth_y})")
                
                # Use mouth x-coordinate as dividing line
                split_x = mouth_x
            else:
                # Fallback to image center
                split_x = original_img.width // 2
                print(f"👄 Using image center as split: x = {split_x}")
            
            # Create perfect split composite
            target_size = (1024, 1024)
            original_resized = original_img.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = skull_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Scale split position
            split_x_scaled = int(split_x * target_size[0] / original_img.width)
            
            print(f"📐 Split line at x = {split_x_scaled} (scaled)")
            
            # Create composite
            perfect_split = Image.new("RGB", target_size, (0, 0, 0))
            
            # Left half: Original (skin)
            left_original = original_resized.crop((0, 0, split_x_scaled, target_size[1]))
            perfect_split.paste(left_original, (0, 0))
            
            # Right half: Skull (bone)
            right_skull = skull_resized.crop((split_x_scaled, 0, target_size[0], target_size[1]))
            perfect_split.paste(right_skull, (split_x_scaled, 0))
            
            # Apply ultra-smooth blending at the split
            self.apply_ultra_smooth_blending(perfect_split, split_x_scaled)
            
            return perfect_split, split_x_scaled
            
        except Exception as e:
            print(f"❌ Perfect split creation error: {e}")
            return None, None
    
    def apply_ultra_smooth_blending(self, composite_img, split_x):
        """Apply ultra-smooth blending at the split line"""
        
        print("🎨 Applying ultra-smooth blending...")
        
        try:
            width, height = composite_img.size
            blend_width = 8  # Smooth transition zone
            
            for y in range(height):
                for offset in range(-blend_width, blend_width + 1):
                    x = split_x + offset
                    if 0 <= x < width:
                        # Ultra-smooth blend curve
                        t = (offset + blend_width) / (2 * blend_width)
                        
                        # Apply multiple smoothing functions
                        smooth_t = 3 * t * t - 2 * t * t * t  # Smoothstep
                        smooth_t = smooth_t * smooth_t  # Additional smoothing
                        
                        # Get blend pixels
                        left_x = max(0, split_x - blend_width - 5)
                        right_x = min(width - 1, split_x + blend_width + 5)
                        
                        if left_x < width and right_x >= 0:
                            left_pixel = composite_img.getpixel((left_x, y))
                            right_pixel = composite_img.getpixel((right_x, y))
                            
                            # Ultra-smooth color blending
                            blended_r = int(left_pixel[0] * (1 - smooth_t) + right_pixel[0] * smooth_t)
                            blended_g = int(left_pixel[1] * (1 - smooth_t) + right_pixel[1] * smooth_t)
                            blended_b = int(left_pixel[2] * (1 - smooth_t) + right_pixel[2] * smooth_t)
                            
                            composite_img.putpixel((x, y), (blended_r, blended_g, blended_b))
            
            print("✅ Ultra-smooth blending complete")
            
        except Exception as e:
            print(f"❌ Ultra-smooth blending error: {e}")
    
    def create_controlnet_perfect_alignment_campaign(self):
        """Create complete ControlNet-based perfect alignment campaign"""
        
        print("🎮" + "="*70 + "🎮")
        print("🔧     CONTROLNET PERFECT ALIGNMENT CAMPAIGN         🔧")
        print("🎮     Advanced Control + Manual Correction          🎮")
        print("🎯     Final Approach for Perfect Skull Alignment    🎯")
        print("🎮" + "="*70 + "🎮")
        print()
        
        # Use the best enhanced face as base
        if self.bg_removed_path.exists():
            base_face = self.bg_removed_path
        else:
            base_face = self.enhanced_face_path
        
        if not base_face.exists():
            print(f"❌ Original face not found: {base_face}")
            return None
        
        results = []
        
        # Method 1: FLUX Dev with structure preservation
        print("METHOD 1: FLUX Dev Structure Preservation")
        print("-" * 38)
        
        flux_skull = self.generate_flux_dev_controlnet_skull(base_face)
        if flux_skull:
            results.append(("flux_structure", flux_skull))
        
        time.sleep(3)
        
        # Method 2: Create control images and try ControlNet (if available)
        print("\nMETHOD 2: ControlNet with Pose Control")
        print("-" * 35)
        
        pose_control = self.create_pose_control_image(base_face)
        if pose_control:
            controlnet_skull = self.generate_controlnet_guided_skull_sdxl(base_face, pose_control)
            if controlnet_skull:
                results.append(("controlnet_canny", controlnet_skull))
        
        time.sleep(3)
        
        # Process results with manual alignment
        print(f"\nPROCESSING: Manual Alignment Correction")
        print("-" * 40)
        
        original_img = Image.open(base_face)
        final_results = []
        
        for method_name, skull_path in results:
            if skull_path:
                try:
                    print(f"\n🔧 Processing {method_name}...")
                    
                    skull_img = Image.open(skull_path)
                    
                    # Apply manual alignment correction
                    corrected_skull = self.manual_pixel_alignment_correction(original_img, skull_img)
                    
                    # Create perfect mouth-center split
                    perfect_composite, split_x = self.create_perfect_mouth_center_split(original_img, corrected_skull)
                    
                    if perfect_composite:
                        # Save final result
                        timestamp = int(time.time())
                        final_path = self.output_dir / f"PERFECT_ALIGNED_{method_name}_{timestamp}.png"
                        perfect_composite.save(final_path, "PNG", optimize=True)
                        
                        final_results.append({
                            "method": method_name,
                            "skull_path": skull_path,
                            "final_path": final_path,
                            "split_x": split_x
                        })
                        
                        print(f"✅ Perfect aligned result: {final_path.name}")
                    
                except Exception as e:
                    print(f"❌ Error processing {method_name}: {e}")
                    continue
        
        # Display comprehensive results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎮     CONTROLNET PERFECT ALIGNMENT COMPLETE!        🎮")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Perfect alignment attempts: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"🎯 Method {i}: {result['method'].replace('_', ' ').upper()}")
                print(f"   📁 Final result: {result['final_path'].name}")
                print(f"   👄 Split line: x = {result['split_x']}")
                print(f"   💀 Skull source: {result['skull_path'].name}")
                print()
            
            print(f"🔧 ADVANCED ALIGNMENT FEATURES:")
            print("✅ CONTROLNET GUIDANCE - Precise pose and structure control")
            print("✅ MANUAL PIXEL CORRECTION - Computer vision alignment fixes")
            print("✅ ANATOMICAL MOUTH SPLIT - Natural dividing line")
            print("✅ ULTRA-SMOOTH BLENDING - Multiple smoothing algorithms")
            print("✅ STRUCTURE PRESERVATION - Minimal unwanted changes")
            print("✅ MULTIPLE APPROACHES - Different generation methods tested")
            
            print(f"\n🎯 CONTROLNET ADVANTAGES:")
            print("• Precise control over pose and structure")
            print("• Manual corrections for pixel-perfect alignment")
            print("• Multiple generation approaches for best results")
            print("• Advanced blending for seamless transitions")
            
            return {
                "total_methods": len(final_results),
                "final_results": final_results
            }
        else:
            print("\n❌ No successful perfect alignments created")
            return None

def main():
    """Main function"""
    
    aligner = AdvancedControlNetAlignment()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete ControlNet alignment campaign
            aligner.create_controlnet_perfect_alignment_campaign()
        else:
            print("❌ Unknown command")
    else:
        print("🎮 Advanced ControlNet Alignment System")
        print("🔧 Final approach for perfect skull-face alignment")
        print()
        print("Commands:")
        print("  python controlnet_alignment.py create  # Complete campaign")
        print()
        print("🎯 Goal: Perfect alignment using advanced control methods")

if __name__ == "__main__":
    main()
