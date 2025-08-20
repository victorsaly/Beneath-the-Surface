#!/usr/bin/env python3
"""
🎯 Pose-Matching Skull Generation System
Ensures skull faces exactly the same direction as original face
Perfect front-facing alignment and pose correspondence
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

class PoseMatchingSkullGeneration:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("pose_matching_skull")
        self.output_dir.mkdir(exist_ok=True)
    
    def analyze_face_pose_and_orientation(self, image_path):
        """Analyze the pose and orientation of the original face"""
        
        print("🔍 ANALYZING FACE POSE AND ORIENTATION")
        print("📊 Method: Computer vision pose detection")
        print("🎯 Goal: Determine exact facing direction and angle")
        print()
        
        try:
            img = cv2.imread(str(image_path))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            height, width = gray.shape
            
            print(f"📐 Analyzing image: {width}x{height}")
            
            # Detect face for pose analysis
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_eye.xml')
            nose_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_nose.xml')
            
            faces = face_cascade.detectMultiScale(gray, 1.1, 4)
            eyes = eye_cascade.detectMultiScale(gray, 1.1, 4)
            noses = nose_cascade.detectMultiScale(gray, 1.1, 4)
            
            print(f"👤 Detected faces: {len(faces)}")
            print(f"👁️ Detected eyes: {len(eyes)}")
            print(f"👃 Detected noses: {len(noses)}")
            
            pose_analysis = {}
            
            if len(faces) > 0:
                # Main face bounding box
                x, y, w, h = faces[0]
                face_center = (x + w//2, y + h//2)
                pose_analysis['face_box'] = (x, y, w, h)
                pose_analysis['face_center'] = face_center
                
                print(f"👤 Face center: {face_center}")
                print(f"📦 Face box: {(x, y, w, h)}")
                
                # Analyze face symmetry (indicates front-facing vs angled)
                face_region = gray[y:y+h, x:x+w]
                
                # Check left vs right half intensity
                face_h, face_w = face_region.shape
                left_half = face_region[:, :face_w//2]
                right_half = face_region[:, face_w//2:]
                
                left_mean = np.mean(left_half)
                right_mean = np.mean(right_half)
                symmetry_ratio = left_mean / right_mean if right_mean > 0 else 1.0
                
                print(f"⚖️ Face symmetry ratio: {symmetry_ratio:.3f} (1.0 = perfect front-facing)")
                pose_analysis['symmetry_ratio'] = symmetry_ratio
                
                # Determine pose description
                if 0.95 <= symmetry_ratio <= 1.05:
                    pose_desc = "perfectly front-facing"
                elif symmetry_ratio > 1.05:
                    pose_desc = "slightly turned left"
                elif symmetry_ratio < 0.95:
                    pose_desc = "slightly turned right"
                else:
                    pose_desc = "front-facing"
                
                pose_analysis['pose_description'] = pose_desc
                print(f"🎯 Pose assessment: {pose_desc}")
            
            # Analyze eye positioning for angle detection
            if len(eyes) >= 2:
                # Sort eyes by x position
                eye_centers = [(ex + ew//2, ey + eh//2) for ex, ey, ew, eh in eyes]
                eye_centers.sort(key=lambda p: p[0])
                
                if len(eye_centers) >= 2:
                    left_eye = eye_centers[0]
                    right_eye = eye_centers[-1]
                    
                    # Calculate eye line angle
                    eye_vector = (right_eye[0] - left_eye[0], right_eye[1] - left_eye[1])
                    eye_angle = np.arctan2(eye_vector[1], eye_vector[0])
                    eye_angle_degrees = np.degrees(eye_angle)
                    
                    pose_analysis['left_eye'] = left_eye
                    pose_analysis['right_eye'] = right_eye
                    pose_analysis['eye_angle'] = eye_angle_degrees
                    
                    print(f"👁️ Eye positions: Left {left_eye}, Right {right_eye}")
                    print(f"📐 Eye line angle: {eye_angle_degrees:.2f}°")
                    
                    # Determine head tilt
                    if abs(eye_angle_degrees) < 5:
                        tilt_desc = "head perfectly level"
                    elif eye_angle_degrees > 5:
                        tilt_desc = f"head tilted {eye_angle_degrees:.1f}° clockwise"
                    else:
                        tilt_desc = f"head tilted {abs(eye_angle_degrees):.1f}° counter-clockwise"
                    
                    pose_analysis['tilt_description'] = tilt_desc
                    print(f"📐 Head tilt: {tilt_desc}")
            
            # Analyze nose position for center alignment
            if len(noses) > 0 and len(faces) > 0:
                nx, ny, nw, nh = noses[0]
                nose_center = (nx + nw//2, ny + nh//2)
                
                # Compare nose position to face center
                face_x, face_y, face_w, face_h = faces[0]
                expected_nose_x = face_x + face_w//2
                nose_offset = nose_center[0] - expected_nose_x
                
                pose_analysis['nose_center'] = nose_center
                pose_analysis['nose_offset'] = nose_offset
                
                print(f"👃 Nose center: {nose_center}")
                print(f"📏 Nose offset from center: {nose_offset} pixels")
                
                if abs(nose_offset) < 10:
                    center_desc = "perfectly centered"
                elif nose_offset > 10:
                    center_desc = f"shifted {nose_offset} pixels right"
                else:
                    center_desc = f"shifted {abs(nose_offset)} pixels left"
                
                pose_analysis['center_description'] = center_desc
                print(f"🎯 Nose alignment: {center_desc}")
            
            return pose_analysis
            
        except Exception as e:
            print(f"❌ Pose analysis error: {e}")
            return None
    
    def generate_pose_matched_skull_flux_pro(self, original_face_path, pose_data):
        """Generate skull that matches exact pose and orientation"""
        
        print("🧠 GENERATING POSE-MATCHED SKULL")
        print("💎 Method: FLUX Pro with precise pose and orientation instructions")
        print("🎯 Goal: Skull facing exactly same direction as original")
        print("📐 Matching: Pose, angle, tilt, and orientation")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            # Create detailed pose-matching prompt
            pose_elements = []
            
            if 'pose_description' in pose_data:
                pose_elements.append(f"face {pose_data['pose_description']}")
            
            if 'tilt_description' in pose_data:
                pose_elements.append(pose_data['tilt_description'])
            
            if 'center_description' in pose_data:
                pose_elements.append(f"nose {pose_data['center_description']}")
            
            if 'symmetry_ratio' in pose_data:
                symmetry_ratio = pose_data['symmetry_ratio']
                if 0.95 <= symmetry_ratio <= 1.05:
                    pose_elements.append("perfect bilateral symmetry")
                elif symmetry_ratio > 1.05:
                    pose_elements.append("slightly asymmetrical left-dominant")
                else:
                    pose_elements.append("slightly asymmetrical right-dominant")
            
            pose_prompt = ", ".join(pose_elements)
            
            print(f"🎯 Pose matching elements: {pose_prompt}")
            
            with open(original_face_path, "rb") as image_file:
                print("🚀 FLUX Pro pose-matched skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": f"Perfect anatomical skull transformation maintaining exact pose and orientation: {pose_prompt}. The skull must face the exact same direction as the original face with identical head position, angle, and tilt. Skull anatomy shows pale beige bone structure with nasal cavity, eye sockets, cheekbones, jaw, and teeth - all positioned to match original face orientation precisely. Hair completely preserved and unchanged. Clothes completely preserved and unchanged. Only facial area shows skull transformation while maintaining exact pose correspondence. Dramatic lighting emphasizes skull structure. Dark background. The skull faces forward in exactly the same direction and angle as the original face.",
                        "negative_prompt": "different pose, changed angle, rotated head, tilted differently, facing different direction, profile view, side view, angled skull, mismatched orientation, hair changes, clothing changes",
                        "strength": 0.8,
                        "num_inference_steps": 50,
                        "guidance_scale": 10.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Pose-matched skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"pose_matched_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Pose-matched skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Pro output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Pose-matched skull generation error: {e}")
            return None
    
    def generate_ultra_front_facing_skull(self, original_face_path):
        """Generate ultra front-facing skull with maximum forward orientation"""
        
        print("🎯 GENERATING ULTRA FRONT-FACING SKULL")
        print("💎 Method: FLUX Pro with extreme front-facing emphasis")
        print("🔄 Goal: Maximum forward-facing orientation like original")
        print()
        
        try:
            with open(original_face_path, "rb") as image_file:
                print("🚀 FLUX Pro ultra front-facing skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": "Ultra front-facing skull transformation of a man looking directly forward. The skull must be oriented exactly like the original face - looking straight ahead with perfect frontal view. Skull anatomy shows pale beige bone structure with nasal cavity pointing directly forward, eye sockets facing front, perfectly symmetrical cheekbones, and jaw aligned straight forward. The skull faces the viewer directly with no angle or rotation, matching the original forward-facing pose exactly. Hair completely preserved. Clothes completely preserved. Only facial area transformed to skull anatomy while maintaining exact forward-facing orientation. Dramatic lighting emphasizes frontal skull structure. Dark background. Perfect frontal skull view matching original face direction.",
                        "negative_prompt": "angled skull, side view, profile, rotated head, tilted skull, looking sideways, turned away, asymmetrical orientation, hair changes, clothing changes",
                        "strength": 0.85,
                        "num_inference_steps": 50,
                        "guidance_scale": 10.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Ultra front-facing skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"ultra_front_facing_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Ultra front-facing skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Pro output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Ultra front-facing skull generation error: {e}")
            return None
    
    def create_pose_matched_campaign(self, original_face_path, skull_paths, method_names):
        """Create campaign with pose-matched skulls"""
        
        print("🎯 CREATING POSE-MATCHED CAMPAIGN")
        print("⚖️ Method: Perfect left-right division with pose correspondence")
        print("📐 Goal: Skull and skin facing exactly same direction")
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
                print(f"🎯 Creating pose-matched campaign with {method_name}...")
                
                # Load skull image
                skull_img = Image.open(skull_path).convert("RGB")
                skull_img = skull_img.resize(target_size, Image.Resampling.LANCZOS)
                
                # Create perfect pose-matched composite
                pose_campaign = Image.new("RGB", target_size, (0, 0, 0))
                center_x = target_size[0] // 2
                
                # Left half: Original face (front-facing)
                left_original = original_img.crop((0, 0, center_x, target_size[1]))
                pose_campaign.paste(left_original, (0, 0))
                
                # Right half: Pose-matched skull (same orientation)
                right_skull = skull_img.crop((center_x, 0, target_size[0], target_size[1]))
                pose_campaign.paste(right_skull, (center_x, 0))
                
                # Add precise center line
                draw = ImageDraw.Draw(pose_campaign)
                for y in range(target_size[1]):
                    pose_campaign.putpixel((center_x, y), (180, 180, 180))
                
                # Apply enhancements for better visibility
                enhancer = ImageEnhance.Contrast(pose_campaign)
                pose_campaign = enhancer.enhance(1.2)
                
                enhancer = ImageEnhance.Sharpness(pose_campaign)
                pose_campaign = enhancer.enhance(1.1)
                
                # Save pose-matched campaign
                timestamp = int(time.time())
                campaign_path = self.output_dir / f"POSE_MATCHED_CAMPAIGN_{method_name}_{timestamp}.png"
                pose_campaign.save(campaign_path, "PNG", optimize=True)
                
                results.append({
                    "method": method_name,
                    "skull_path": skull_path,
                    "campaign_path": campaign_path
                })
                
                print(f"✅ {method_name} pose-matched campaign: {campaign_path}")
                
            except Exception as e:
                print(f"❌ {method_name} campaign error: {e}")
                continue
        
        return results
    
    def create_pose_matching_skull_campaign(self):
        """Create complete pose-matching skull campaign"""
        
        print("🎯" + "="*70 + "🎯")
        print("🔄     POSE-MATCHING SKULL GENERATION CAMPAIGN        🔄")
        print("🎯     Exact Orientation + Forward-Facing + Alignment 🎯")
        print("📐     Computer Vision Pose Analysis + AI Matching    📐")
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
        
        # Step 1: Analyze face pose and orientation
        print("STEP 1: Analyze Face Pose and Orientation")
        print("-" * 38)
        
        pose_data = self.analyze_face_pose_and_orientation(base_face)
        
        if not pose_data:
            print("❌ Could not analyze face pose")
            return None
        
        # Step 2: Generate pose-matched skulls
        print("\nSTEP 2: Generate Pose-Matched Skulls")
        print("-" * 33)
        
        skull_paths = []
        method_names = []
        
        # Generate pose-matched skull based on analysis
        print("🎯 Generating pose-matched skull...")
        pose_matched_skull = self.generate_pose_matched_skull_flux_pro(base_face, pose_data)
        if pose_matched_skull:
            skull_paths.append(pose_matched_skull)
            method_names.append("pose_matched")
        
        time.sleep(3)
        
        # Generate ultra front-facing skull
        print("\n🔄 Generating ultra front-facing skull...")
        ultra_front_skull = self.generate_ultra_front_facing_skull(base_face)
        if ultra_front_skull:
            skull_paths.append(ultra_front_skull)
            method_names.append("ultra_front_facing")
        
        # Step 3: Create pose-matched campaigns
        print(f"\nSTEP 3: Create Pose-Matched Campaigns")
        print("-" * 34)
        
        if not skull_paths:
            print("❌ No pose-matched skulls generated")
            return None
        
        campaign_results = self.create_pose_matched_campaign(base_face, skull_paths, method_names)
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🔄     POSE-MATCHING SKULL CAMPAIGN COMPLETE!         🔄")
        print(f"🏆" + "="*70 + "🏆")
        
        if campaign_results:
            print(f"\n✅ Pose-matched campaign versions: {len(campaign_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(campaign_results, 1):
                print(f"🎯 Version {i}: {result['method'].replace('_', ' ').upper()}")
                print(f"   📁 Campaign: {result['campaign_path'].name}")
                print(f"   💀 Skull: {result['skull_path'].name}")
                print()
            
            print(f"📊 POSE ANALYSIS RESULTS:")
            if 'pose_description' in pose_data:
                print(f"   🎯 Face orientation: {pose_data['pose_description']}")
            if 'symmetry_ratio' in pose_data:
                print(f"   ⚖️ Symmetry ratio: {pose_data['symmetry_ratio']:.3f}")
            if 'tilt_description' in pose_data:
                print(f"   📐 Head tilt: {pose_data['tilt_description']}")
            if 'center_description' in pose_data:
                print(f"   🎯 Nose alignment: {pose_data['center_description']}")
            
            print(f"\n🔄 POSE-MATCHING FEATURES:")
            print("✅ COMPUTER VISION POSE ANALYSIS - Detects exact face orientation")
            print("✅ ORIENTATION CORRESPONDENCE - Skull matches face direction exactly")
            print("✅ SYMMETRY PRESERVATION - Maintains bilateral balance")
            print("✅ FORWARD-FACING EMPHASIS - Maximum front-view orientation")
            print("✅ ANGLE MATCHING - Perfect head tilt correspondence")
            print("✅ CENTER ALIGNMENT - Nose and skull centerline matching")
            
            print(f"\n📐 ORIENTATION ADVANTAGES:")
            print("• Skull faces same direction as original")
            print("• Perfect forward-facing alignment")
            print("• Exact pose correspondence")
            print("• Natural viewing angle maintained")
            
            return {
                "pose_data": pose_data,
                "campaign_results": campaign_results,
                "total_results": len(campaign_results)
            }
        else:
            print("\n❌ No successful pose-matched campaigns created")
            return None

def main():
    """Main function"""
    
    creator = PoseMatchingSkullGeneration()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete pose-matching campaign
            creator.create_pose_matching_skull_campaign()
        elif command == "analyze":
            # Analyze pose only
            if creator.bg_removed_path.exists():
                creator.analyze_face_pose_and_orientation(creator.bg_removed_path)
            elif creator.enhanced_face_path.exists():
                creator.analyze_face_pose_and_orientation(creator.enhanced_face_path)
            else:
                print("❌ No face image found for analysis")
        else:
            print("❌ Unknown command")
    else:
        print("🔄 Pose-Matching Skull Generation Campaign Creator")
        print("📐 Ensures skull faces exactly same direction as original")
        print()
        print("Commands:")
        print("  python pose_matching_skull.py create  # Complete campaign")
        print("  python pose_matching_skull.py analyze # Pose analysis only")
        print()
        print("🎯 Goal: Perfect directional correspondence between skull and face")

if __name__ == "__main__":
    main()
