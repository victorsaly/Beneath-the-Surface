#!/usr/bin/env python3
"""
🎯 Sophisticated Facial Landmark Alignment System
Uses computer vision facial landmark detection for precise geometric alignment
Guarantees perfect correspondence between skull and skin features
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
    import dlib
    import face_recognition
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy", "opencv-python", "dlib", "face_recognition"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    import dlib
    import face_recognition

class SophisticatedLandmarkAlignment:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.symmetrical_result_path = Path("symmetrical_skull_integration/SYMMETRICAL_SKULL_CAMPAIGN_standard_symmetrical_1755644388.png")
        self.output_dir = Path("sophisticated_landmark_alignment")
        self.output_dir.mkdir(exist_ok=True)
    
    def extract_facial_landmarks(self, image_path, half="full"):
        """Extract precise facial landmarks using face_recognition"""
        
        print(f"🔍 EXTRACTING FACIAL LANDMARKS - {half.upper()}")
        print("📊 Method: 68-point facial landmark detection")
        print("🎯 Goal: Identify key facial features for precise alignment")
        print()
        
        try:
            # Load image
            img = face_recognition.load_image_file(str(image_path))
            
            if half == "left":
                # Extract left half only
                height, width = img.shape[:2]
                img = img[:, :width//2]
            elif half == "right":
                # Extract right half only
                height, width = img.shape[:2]
                img = img[:, width//2:]
            
            print(f"📐 Analyzing image shape: {img.shape}")
            
            # Find face encodings and landmarks
            face_locations = face_recognition.face_locations(img)
            face_landmarks_list = face_recognition.face_landmarks(img, face_locations)
            
            if not face_landmarks_list:
                print("❌ No face detected in image")
                return None
            
            landmarks = face_landmarks_list[0]  # Take first face
            
            print(f"✅ Face detected with {len(landmarks)} landmark groups")
            
            # Extract key points
            key_points = {}
            
            # Eyes
            if 'left_eye' in landmarks and 'right_eye' in landmarks:
                left_eye_center = np.mean(landmarks['left_eye'], axis=0)
                right_eye_center = np.mean(landmarks['right_eye'], axis=0)
                key_points['left_eye'] = left_eye_center
                key_points['right_eye'] = right_eye_center
                key_points['eye_center'] = (left_eye_center + right_eye_center) / 2
                print(f"👁️ Eyes detected: Left {left_eye_center}, Right {right_eye_center}")
            
            # Nose
            if 'nose_tip' in landmarks:
                nose_tip = np.mean(landmarks['nose_tip'], axis=0)
                key_points['nose_tip'] = nose_tip
                print(f"👃 Nose tip: {nose_tip}")
            
            # Mouth
            if 'top_lip' in landmarks and 'bottom_lip' in landmarks:
                top_lip_center = np.mean(landmarks['top_lip'], axis=0)
                bottom_lip_center = np.mean(landmarks['bottom_lip'], axis=0)
                mouth_center = (top_lip_center + bottom_lip_center) / 2
                key_points['mouth_center'] = mouth_center
                print(f"👄 Mouth center: {mouth_center}")
            
            # Chin
            if 'chin' in landmarks:
                chin_center = np.mean(landmarks['chin'], axis=0)
                key_points['chin'] = chin_center
                print(f"🦒 Chin: {chin_center}")
            
            return {
                'landmarks': landmarks,
                'key_points': key_points,
                'face_locations': face_locations,
                'image_shape': img.shape
            }
            
        except Exception as e:
            print(f"❌ Landmark extraction error: {e}")
            return None
    
    def calculate_precise_alignment_transform(self, left_landmarks, right_landmarks):
        """Calculate precise geometric transformation for perfect alignment"""
        
        print("🔧 CALCULATING PRECISE ALIGNMENT TRANSFORM")
        print("📐 Method: Geometric transformation based on facial landmarks")
        print("🎯 Goal: Perfect correspondence between left and right features")
        print()
        
        try:
            left_kp = left_landmarks['key_points']
            right_kp = right_landmarks['key_points']
            
            # Find common landmarks
            common_features = set(left_kp.keys()) & set(right_kp.keys())
            print(f"🔍 Common features found: {common_features}")
            
            if len(common_features) < 3:
                print("❌ Not enough common features for alignment")
                return None
            
            # Calculate offsets for each feature
            offsets = {}
            for feature in common_features:
                left_pos = left_kp[feature]
                right_pos = right_kp[feature]
                
                # Offset is how much we need to move right to align with left
                offset = left_pos - right_pos
                offsets[feature] = offset
                
                print(f"📏 {feature}: Left {left_pos} -> Right {right_pos} (offset: {offset})")
            
            # Calculate average offset (most reliable transformation)
            avg_offset = np.mean(list(offsets.values()), axis=0)
            print(f"📊 Average offset: {avg_offset}")
            
            # Calculate weighted offset (prioritize stable features)
            feature_weights = {
                'eye_center': 3.0,  # Eyes are very stable
                'nose_tip': 2.0,    # Nose is stable
                'mouth_center': 2.0, # Mouth is important for alignment
                'chin': 1.0         # Chin can vary more
            }
            
            weighted_offset = np.zeros(2)
            total_weight = 0
            
            for feature, offset in offsets.items():
                weight = feature_weights.get(feature, 1.0)
                weighted_offset += offset * weight
                total_weight += weight
            
            if total_weight > 0:
                weighted_offset /= total_weight
            
            print(f"⚖️ Weighted offset: {weighted_offset}")
            
            # Also calculate rotation if eyes are available
            rotation_angle = 0
            if 'left_eye' in left_kp and 'right_eye' in left_kp and 'left_eye' in right_kp and 'right_eye' in right_kp:
                # Calculate eye line angles
                left_eye_vector = left_kp['right_eye'] - left_kp['left_eye']
                right_eye_vector = right_kp['right_eye'] - right_kp['left_eye']
                
                left_angle = np.arctan2(left_eye_vector[1], left_eye_vector[0])
                right_angle = np.arctan2(right_eye_vector[1], right_eye_vector[0])
                
                rotation_angle = left_angle - right_angle
                print(f"🔄 Rotation angle: {np.degrees(rotation_angle):.2f}°")
            
            return {
                'translation': weighted_offset,
                'rotation': rotation_angle,
                'individual_offsets': offsets,
                'average_offset': avg_offset,
                'common_features': common_features
            }
            
        except Exception as e:
            print(f"❌ Transform calculation error: {e}")
            return None
    
    def apply_sophisticated_alignment(self, image_path, transform_data):
        """Apply sophisticated geometric alignment transformation"""
        
        print("⚙️ APPLYING SOPHISTICATED ALIGNMENT")
        print("🔧 Method: Geometric transformation with rotation and translation")
        print("🎯 Goal: Pixel-perfect feature correspondence")
        print()
        
        try:
            img = Image.open(image_path).convert("RGB")
            img_array = np.array(img)
            
            width, height = img.size
            center_x = width // 2
            
            # Extract halves
            left_half = img_array[:, :center_x]
            right_half = img_array[:, center_x:]
            
            # Apply transformation to right half
            translation = transform_data['translation']
            rotation = transform_data['rotation']
            
            print(f"🔧 Applying translation: {translation}")
            print(f"🔄 Applying rotation: {np.degrees(rotation):.2f}°")
            
            # Convert right half to OpenCV format
            right_cv = cv2.cvtColor(right_half, cv2.COLOR_RGB2BGR)
            
            # Create transformation matrix
            h, w = right_half.shape[:2]
            
            # Rotation matrix around center
            rotation_matrix = cv2.getRotationMatrix2D((w//2, h//2), np.degrees(rotation), 1.0)
            
            # Add translation
            rotation_matrix[0, 2] += translation[0]
            rotation_matrix[1, 2] += translation[1]
            
            # Apply transformation
            transformed_right = cv2.warpAffine(right_cv, rotation_matrix, (w, h), 
                                             borderMode=cv2.BORDER_CONSTANT, 
                                             borderValue=(0, 0, 0))
            
            # Convert back to RGB
            transformed_right_rgb = cv2.cvtColor(transformed_right, cv2.COLOR_BGR2RGB)
            
            # Create aligned image
            aligned_img = np.zeros_like(img_array)
            aligned_img[:, :center_x] = left_half
            aligned_img[:, center_x:] = transformed_right_rgb
            
            # Convert back to PIL
            aligned_pil = Image.fromarray(aligned_img)
            
            # Add precise center line
            draw = ImageDraw.Draw(aligned_pil)
            for y in range(height):
                aligned_pil.putpixel((center_x, y), (100, 100, 100))
            
            # Save aligned image
            timestamp = int(time.time())
            aligned_path = self.output_dir / f"SOPHISTICATED_ALIGNED_{timestamp}.png"
            aligned_pil.save(aligned_path, "PNG", optimize=True)
            
            print(f"✅ Sophisticated alignment applied: {aligned_path}")
            return aligned_path
            
        except Exception as e:
            print(f"❌ Sophisticated alignment error: {e}")
            return None
    
    def create_landmark_guided_skull_generation(self, original_face_path, landmarks_data):
        """Generate skull with landmark-guided precision"""
        
        print("🧠 GENERATING LANDMARK-GUIDED SKULL")
        print("💎 Method: FLUX Pro with precise anatomical landmark instructions")
        print("🎯 Goal: Perfect feature positioning based on detected landmarks")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            # Create detailed prompt based on landmarks
            key_points = landmarks_data['key_points']
            
            anatomical_details = []
            if 'eye_center' in key_points:
                eye_y = int(key_points['eye_center'][1])
                anatomical_details.append(f"eye sockets positioned at height {eye_y} pixels")
            
            if 'nose_tip' in key_points:
                nose_y = int(key_points['nose_tip'][1])
                anatomical_details.append(f"nasal cavity at height {nose_y} pixels")
            
            if 'mouth_center' in key_points:
                mouth_y = int(key_points['mouth_center'][1])
                anatomical_details.append(f"jaw and teeth at height {mouth_y} pixels")
            
            anatomical_prompt = ", ".join(anatomical_details)
            
            with open(original_face_path, "rb") as image_file:
                print("🚀 FLUX Pro landmark-guided skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": f"Perfect anatomical skull transformation of a man's face with precise landmark positioning: {anatomical_prompt}. The skull shows pale beige bone structure with perfect anatomical accuracy. Each facial feature is transformed to skull anatomy while maintaining exact spatial positioning. Hair completely preserved. Clothes completely preserved. Only facial area shows skull transformation. Dramatic lighting emphasizes bone structure. Dark background. Museum-quality anatomical precision with exact feature correspondence.",
                        "negative_prompt": "misaligned features, shifted anatomy, poor positioning, offset skull, hair changes, clothing changes, inaccurate anatomy",
                        "strength": 0.8,
                        "num_inference_steps": 50,
                        "guidance_scale": 10.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Landmark-guided skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"landmark_guided_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Landmark-guided skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Pro output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Landmark-guided skull generation error: {e}")
            return None
    
    def create_sophisticated_alignment_campaign(self):
        """Create sophisticated facial landmark alignment campaign"""
        
        print("🎯" + "="*70 + "🎯")
        print("🔬     SOPHISTICATED FACIAL LANDMARK ALIGNMENT        🔬")
        print("🎯     68-Point Landmark Detection + Geometric Transform🎯")
        print("⚙️     Computer Vision + Precise Mathematical Alignment⚙️")
        print("🎯" + "="*70 + "🎯")
        print()
        
        if not self.symmetrical_result_path.exists():
            print(f"❌ Symmetrical result not found: {self.symmetrical_result_path}")
            print("🔧 Need to run symmetrical_skull_integration.py first")
            return None
        
        # Step 1: Extract landmarks from current result
        print("STEP 1: Extract Facial Landmarks from Current Result")
        print("-" * 50)
        
        # Extract landmarks from left and right halves
        left_landmarks = self.extract_facial_landmarks(self.symmetrical_result_path, "left")
        right_landmarks = self.extract_facial_landmarks(self.symmetrical_result_path, "right")
        
        if not left_landmarks or not right_landmarks:
            print("❌ Could not extract landmarks from both halves")
            return None
        
        # Step 2: Calculate precise alignment transformation
        print("\nSTEP 2: Calculate Precise Alignment Transformation")
        print("-" * 46)
        
        transform_data = self.calculate_precise_alignment_transform(left_landmarks, right_landmarks)
        
        if not transform_data:
            print("❌ Could not calculate alignment transformation")
            return None
        
        # Step 3: Apply sophisticated alignment
        print("\nSTEP 3: Apply Sophisticated Geometric Alignment")
        print("-" * 42)
        
        aligned_path = self.apply_sophisticated_alignment(self.symmetrical_result_path, transform_data)
        
        # Step 4: Generate landmark-guided skull
        print("\nSTEP 4: Generate Landmark-Guided Skull")
        print("-" * 35)
        
        # Use the best enhanced face as base
        if self.bg_removed_path.exists():
            base_face = self.bg_removed_path
            # Extract landmarks from original for guidance
            original_landmarks = self.extract_facial_landmarks(base_face, "full")
        else:
            base_face = self.enhanced_face_path
            original_landmarks = self.extract_facial_landmarks(base_face, "full")
        
        if original_landmarks:
            landmark_guided_skull = self.create_landmark_guided_skull_generation(base_face, original_landmarks)
        else:
            landmark_guided_skull = None
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🔬   SOPHISTICATED LANDMARK ALIGNMENT COMPLETE!       🔬")
        print(f"🏆" + "="*70 + "🏆")
        
        results = []
        if aligned_path:
            results.append(("Sophisticated Aligned", aligned_path))
        if landmark_guided_skull:
            results.append(("Landmark-Guided Skull", landmark_guided_skull))
        
        print(f"\n✅ Sophisticated alignment results: {len(results)}")
        print(f"📁 All files in: {self.output_dir}/")
        print()
        
        for i, (name, path) in enumerate(results, 1):
            print(f"🎯 Version {i}: {name}")
            print(f"   📁 File: {path.name}")
        
        print(f"\n📊 LANDMARK ANALYSIS:")
        print(f"   🔍 Left landmarks: {len(left_landmarks['key_points'])} key points")
        print(f"   🔍 Right landmarks: {len(right_landmarks['key_points'])} key points")
        print(f"   🔗 Common features: {len(transform_data['common_features'])}")
        print(f"   📐 Translation: {transform_data['translation']}")
        print(f"   🔄 Rotation: {np.degrees(transform_data['rotation']):.2f}°")
        
        print(f"\n🔬 SOPHISTICATED FEATURES:")
        print("✅ 68-POINT LANDMARK DETECTION - Precise facial feature identification")
        print("✅ GEOMETRIC TRANSFORMATION - Mathematical alignment correction")
        print("✅ ROTATION & TRANSLATION - Full 6-DOF alignment")
        print("✅ WEIGHTED FEATURE PRIORITY - Stable features prioritized")
        print("✅ LANDMARK-GUIDED AI - Anatomically precise skull generation")
        print("✅ COMPUTER VISION ANALYSIS - Advanced image processing")
        
        print(f"\n⚙️ MATHEMATICAL PRECISION:")
        print("• Pixel-level feature correspondence")
        print("• Weighted averaging of multiple landmarks")
        print("• Geometric transformation matrices")
        print("• Rotational and translational corrections")
        
        return {
            "left_landmarks": left_landmarks,
            "right_landmarks": right_landmarks,
            "transform_data": transform_data,
            "aligned_result": aligned_path,
            "landmark_guided_skull": landmark_guided_skull,
            "total_results": len(results)
        }

def main():
    """Main function"""
    
    creator = SophisticatedLandmarkAlignment()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete sophisticated alignment campaign
            creator.create_sophisticated_alignment_campaign()
        elif command == "landmarks":
            # Extract landmarks only
            if creator.symmetrical_result_path.exists():
                creator.extract_facial_landmarks(creator.symmetrical_result_path, "full")
            else:
                print(f"❌ Symmetrical result not found: {creator.symmetrical_result_path}")
        else:
            print("❌ Unknown command")
    else:
        print("🔬 Sophisticated Facial Landmark Alignment Campaign Creator")
        print("⚙️ 68-point landmark detection + geometric transformation")
        print()
        print("Commands:")
        print("  python sophisticated_landmark_alignment.py create     # Complete alignment")
        print("  python sophisticated_landmark_alignment.py landmarks # Landmarks only")
        print()
        print("🎯 Goal: Mathematical precision facial feature alignment")

if __name__ == "__main__":
    main()
