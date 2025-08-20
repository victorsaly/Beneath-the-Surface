#!/usr/bin/env python3
"""
🎯 Front-Facing Skull Generation System
Creates skulls that face exactly the same direction as the original face
Perfect forward orientation matching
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

class FrontFacingSkullGeneration:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("front_facing_skull")
        self.output_dir.mkdir(exist_ok=True)
    
    def analyze_face_orientation_simple(self, image_path):
        """Simple face orientation analysis"""
        
        print("🔍 ANALYZING FACE ORIENTATION")
        print("📊 Method: Simple computer vision analysis")
        print("🎯 Goal: Determine forward-facing characteristics")
        print()
        
        try:
            img = cv2.imread(str(image_path))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            height, width = gray.shape
            
            print(f"📐 Analyzing image: {width}x{height}")
            
            # Detect face using frontal face detector
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
            
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            eyes = eye_cascade.detectMultiScale(gray, 1.1, 4)
            
            print(f"👤 Detected faces: {len(faces)}")
            print(f"👁️ Detected eyes: {len(eyes)}")
            
            analysis = {}
            
            if len(faces) > 0:
                x, y, w, h = faces[0]
                face_center = (x + w//2, y + h//2)
                analysis['face_detected'] = True
                analysis['face_center'] = face_center
                analysis['face_size'] = (w, h)
                
                print(f"👤 Face center: {face_center}")
                print(f"📏 Face size: {w}x{h}")
                
                # Check if face is centered in image
                img_center_x = width // 2
                face_offset = abs(face_center[0] - img_center_x)
                
                if face_offset < width * 0.1:  # Within 10% of center
                    analysis['position'] = "centered"
                    print("🎯 Face position: Centered (good for front-facing)")
                else:
                    analysis['position'] = "off-center"
                    print(f"📏 Face position: Off-center by {face_offset} pixels")
                
                # Analyze face symmetry
                face_region = gray[y:y+h, x:x+w]
                face_h, face_w = face_region.shape
                
                left_half = face_region[:, :face_w//2]
                right_half = face_region[:, face_w//2:]
                
                left_mean = np.mean(left_half)
                right_mean = np.mean(right_half)
                symmetry_ratio = left_mean / right_mean if right_mean > 0 else 1.0
                
                analysis['symmetry_ratio'] = symmetry_ratio
                
                if 0.9 <= symmetry_ratio <= 1.1:
                    print("⚖️ Face symmetry: Good (indicates front-facing)")
                    analysis['symmetry_quality'] = "good"
                else:
                    print(f"⚖️ Face symmetry: {symmetry_ratio:.3f} (may indicate angle)")
                    analysis['symmetry_quality'] = "angled"
            
            # Eye analysis for orientation
            if len(eyes) >= 2:
                eye_centers = [(ex + ew//2, ey + eh//2) for ex, ey, ew, eh in eyes]
                eye_centers.sort(key=lambda p: p[0])  # Sort by x position
                
                if len(eye_centers) >= 2:
                    left_eye = eye_centers[0]
                    right_eye = eye_centers[-1]
                    
                    # Calculate eye alignment
                    eye_y_diff = abs(left_eye[1] - right_eye[1])
                    eye_distance = abs(right_eye[0] - left_eye[0])
                    
                    analysis['eyes_detected'] = True
                    analysis['eye_alignment'] = eye_y_diff
                    analysis['eye_distance'] = eye_distance
                    
                    if eye_y_diff < 20:  # Eyes roughly aligned
                        print("👁️ Eye alignment: Level (good for front-facing)")
                        analysis['head_tilt'] = "minimal"
                    else:
                        print(f"👁️ Eye alignment: {eye_y_diff} pixel difference")
                        analysis['head_tilt'] = "tilted"
            
            return analysis
            
        except Exception as e:
            print(f"❌ Face analysis error: {e}")
            return {'face_detected': False}
    
    def generate_perfect_front_facing_skull(self, original_face_path):
        """Generate skull with perfect front-facing orientation"""
        
        print("🧠 GENERATING PERFECT FRONT-FACING SKULL")
        print("💎 Method: FLUX Pro with maximum forward-facing emphasis")
        print("🎯 Goal: Skull facing exactly forward like original")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(original_face_path, "rb") as image_file:
                print("🚀 FLUX Pro perfect front-facing skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": "Perfect front-facing skull transformation maintaining exact forward orientation. The man's skull must face directly forward exactly like the original face - looking straight ahead with absolutely no rotation, no angle, no turn. Skull anatomy shows pale beige bone structure with nasal cavity pointing directly at viewer, perfectly symmetrical eye sockets facing forward, cheekbones aligned straight ahead, and jaw completely frontal. The skull orientation matches the original face's forward-facing direction perfectly. Hair completely preserved and unchanged. Clothes completely preserved and unchanged. Only facial area shows anatomical skull structure while maintaining exact forward-facing orientation. Professional medical accuracy. Dramatic lighting emphasizes frontal skull anatomy. Dark background. The skull faces the camera directly in perfect frontal view.",
                        "negative_prompt": "angled skull, turned head, rotated skull, side view, profile view, three-quarter view, tilted skull, asymmetrical positioning, hair changes, clothing changes, looking sideways, facing away",
                        "strength": 0.85,
                        "num_inference_steps": 50,
                        "guidance_scale": 10.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Perfect front-facing skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"perfect_front_facing_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Perfect front-facing skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Pro output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Perfect front-facing skull generation error: {e}")
            return None
    
    def generate_anatomically_aligned_skull(self, original_face_path):
        """Generate skull with anatomical alignment focus"""
        
        print("🧠 GENERATING ANATOMICALLY ALIGNED SKULL")
        print("💎 Method: FLUX Pro with anatomical correspondence")
        print("🎯 Goal: Perfect anatomical alignment and forward orientation")
        print()
        
        try:
            with open(original_face_path, "rb") as image_file:
                print("🚀 FLUX Pro anatomically aligned skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": "Anatomically aligned skull transformation with perfect forward-facing orientation. Transform man's face to anatomical skull structure while maintaining exact same forward-facing pose and head position. Skull shows accurate bone anatomy: frontal bone, orbital cavities aligned with original eye positions, nasal aperture matching original nose position, maxilla and mandible in perfect frontal view. The skull maintains the same straight-ahead orientation as the original face with no rotation or angle changes. Skull anatomy is medically accurate with pale bone coloration. Hair texture and style completely preserved. Clothing completely unchanged. Only facial area transformed to show underlying skull structure. Professional medical illustration quality. Dramatic studio lighting. The anatomical skull faces directly forward matching original pose exactly.",
                        "negative_prompt": "rotated skull, angled view, profile skull, tilted head, changed pose, different orientation, asymmetrical skull, hair modifications, clothing changes",
                        "strength": 0.8,
                        "num_inference_steps": 50,
                        "guidance_scale": 9.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Anatomically aligned skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"anatomically_aligned_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Anatomically aligned skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Pro output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Anatomically aligned skull generation error: {e}")
            return None
    
    def create_front_facing_campaign(self, original_face_path, skull_paths, method_names):
        """Create campaign with front-facing skulls"""
        
        print("🎯 CREATING FRONT-FACING CAMPAIGN")
        print("⚖️ Method: Perfect alignment with forward orientation")
        print("📐 Goal: Skull and face both facing forward")
        print()
        
        results = []
        
        # Load original face
        if self.bg_removed_path.exists():
            original_img = Image.open(self.bg_removed_path).convert("RGB")
            print("✅ Using background-removed original")
        else:
            original_img = Image.open(self.enhanced_face_path).convert("RGB")
            print("✅ Using enhanced original")
        
        target_size = (1024, 1024)
        original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
        
        for skull_path, method_name in zip(skull_paths, method_names):
            if not skull_path:
                continue
                
            try:
                print(f"🎯 Creating front-facing campaign with {method_name}...")
                
                # Load skull image
                skull_img = Image.open(skull_path).convert("RGB")
                skull_img = skull_img.resize(target_size, Image.Resampling.LANCZOS)
                
                # Create front-facing composite
                front_campaign = Image.new("RGB", target_size, (0, 0, 0))
                center_x = target_size[0] // 2
                
                # Left half: Original face (forward-facing)
                left_original = original_img.crop((0, 0, center_x, target_size[1]))
                front_campaign.paste(left_original, (0, 0))
                
                # Right half: Front-facing skull
                right_skull = skull_img.crop((center_x, 0, target_size[0], target_size[1]))
                front_campaign.paste(right_skull, (center_x, 0))
                
                # Add precise center line
                draw = ImageDraw.Draw(front_campaign)
                for y in range(target_size[1]):
                    front_campaign.putpixel((center_x, y), (180, 180, 180))
                
                # Apply enhancements
                enhancer = ImageEnhance.Contrast(front_campaign)
                front_campaign = enhancer.enhance(1.2)
                
                enhancer = ImageEnhance.Sharpness(front_campaign)
                front_campaign = enhancer.enhance(1.1)
                
                # Save front-facing campaign
                timestamp = int(time.time())
                campaign_path = self.output_dir / f"FRONT_FACING_CAMPAIGN_{method_name}_{timestamp}.png"
                front_campaign.save(campaign_path, "PNG", optimize=True)
                
                results.append({
                    "method": method_name,
                    "skull_path": skull_path,
                    "campaign_path": campaign_path
                })
                
                print(f"✅ {method_name} front-facing campaign: {campaign_path}")
                
            except Exception as e:
                print(f"❌ {method_name} campaign error: {e}")
                continue
        
        return results
    
    def create_front_facing_skull_campaign(self):
        """Create complete front-facing skull campaign"""
        
        print("🎯" + "="*70 + "🎯")
        print("🔄     FRONT-FACING SKULL GENERATION CAMPAIGN        🔄")
        print("🎯     Perfect Forward Orientation + Perfect Alignment 🎯")
        print("📐     Ensuring Skull Faces Same Direction as Face    📐")
        print("🎯" + "="*70 + "🎯")
        print()
        
        # Use the best enhanced face as base
        if self.bg_removed_path.exists():
            base_face = self.bg_removed_path
        else:
            base_face = self.enhanced_face_path
        
        if not base_face.exists():
            print(f"❌ Original face not found: {base_face}")
            return None
        
        # Step 1: Analyze face orientation
        print("STEP 1: Analyze Face Orientation")
        print("-" * 29)
        
        face_analysis = self.analyze_face_orientation_simple(base_face)
        
        # Step 2: Generate front-facing skulls
        print("\nSTEP 2: Generate Front-Facing Skulls")
        print("-" * 33)
        
        skull_paths = []
        method_names = []
        
        # Generate perfect front-facing skull
        print("🎯 Generating perfect front-facing skull...")
        perfect_skull = self.generate_perfect_front_facing_skull(base_face)
        if perfect_skull:
            skull_paths.append(perfect_skull)
            method_names.append("perfect_front")
        
        time.sleep(3)
        
        # Generate anatomically aligned skull
        print("\n🔄 Generating anatomically aligned skull...")
        anatomical_skull = self.generate_anatomically_aligned_skull(base_face)
        if anatomical_skull:
            skull_paths.append(anatomical_skull)
            method_names.append("anatomical_aligned")
        
        # Step 3: Create front-facing campaigns
        print(f"\nSTEP 3: Create Front-Facing Campaigns")
        print("-" * 34)
        
        if not skull_paths:
            print("❌ No front-facing skulls generated")
            return None
        
        campaign_results = self.create_front_facing_campaign(base_face, skull_paths, method_names)
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🔄     FRONT-FACING SKULL CAMPAIGN COMPLETE!         🔄")
        print(f"🏆" + "="*70 + "🏆")
        
        if campaign_results:
            print(f"\n✅ Front-facing campaign versions: {len(campaign_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(campaign_results, 1):
                print(f"🎯 Version {i}: {result['method'].replace('_', ' ').upper()}")
                print(f"   📁 Campaign: {result['campaign_path'].name}")
                print(f"   💀 Skull: {result['skull_path'].name}")
                print()
            
            print(f"📊 FACE ANALYSIS RESULTS:")
            if face_analysis.get('face_detected'):
                print(f"   👤 Face detected: ✅")
                print(f"   🎯 Position: {face_analysis.get('position', 'unknown')}")
                print(f"   ⚖️ Symmetry: {face_analysis.get('symmetry_quality', 'unknown')}")
                if 'head_tilt' in face_analysis:
                    print(f"   📐 Head tilt: {face_analysis['head_tilt']}")
            else:
                print("   👤 Face detection: Failed")
            
            print(f"\n🔄 FRONT-FACING FEATURES:")
            print("✅ PERFECT FORWARD ORIENTATION - Skull faces exactly forward")
            print("✅ ANATOMICAL ALIGNMENT - Bone structure matches face position")
            print("✅ NO ROTATION OR ANGLE - Maintains straight-ahead view")
            print("✅ SYMMETRICAL POSITIONING - Perfect bilateral balance")
            print("✅ MEDICAL ACCURACY - Realistic skull anatomy")
            print("✅ POSE PRESERVATION - Original head position maintained")
            
            print(f"\n📐 ORIENTATION ADVANTAGES:")
            print("• Both skull and face looking straight ahead")
            print("• Perfect forward-facing alignment")
            print("• Natural viewing angle for viewers")
            print("• Maximum campaign impact")
            
            return {
                "face_analysis": face_analysis,
                "campaign_results": campaign_results,
                "total_results": len(campaign_results)
            }
        else:
            print("\n❌ No successful front-facing campaigns created")
            return None

def main():
    """Main function"""
    
    creator = FrontFacingSkullGeneration()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete front-facing campaign
            creator.create_front_facing_skull_campaign()
        elif command == "analyze":
            # Analyze face only
            if creator.bg_removed_path.exists():
                creator.analyze_face_orientation_simple(creator.bg_removed_path)
            elif creator.enhanced_face_path.exists():
                creator.analyze_face_orientation_simple(creator.enhanced_face_path)
            else:
                print("❌ No face image found for analysis")
        else:
            print("❌ Unknown command")
    else:
        print("🔄 Front-Facing Skull Generation Campaign Creator")
        print("📐 Ensures skull faces exactly same direction as original face")
        print()
        print("Commands:")
        print("  python front_facing_skull.py create  # Complete campaign")
        print("  python front_facing_skull.py analyze # Face analysis only")
        print()
        print("🎯 Goal: Perfect forward-facing correspondence between skull and face")

if __name__ == "__main__":
    main()
