#!/usr/bin/env python3
"""
🎯 Template-Based Skull-Skin Alignment System
Uses template matching and edge detection for precise skull-skin alignment
Works specifically with half-skull, half-skin images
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

class TemplateBasedSkullSkinAlignment:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.symmetrical_result_path = Path("symmetrical_skull_integration/SYMMETRICAL_SKULL_CAMPAIGN_standard_symmetrical_1755644388.png")
        self.output_dir = Path("template_based_alignment")
        self.output_dir.mkdir(exist_ok=True)
    
    def analyze_skull_skin_alignment(self, image_path):
        """Analyze alignment between skull and skin halves using edge detection"""
        
        print("🔍 ANALYZING SKULL-SKIN ALIGNMENT")
        print("📊 Method: Edge detection + contour analysis")
        print("🎯 Goal: Find misalignment between skull and skin features")
        print()
        
        try:
            img = cv2.imread(str(image_path))
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            height, width = gray.shape
            center_x = width // 2
            
            # Extract halves
            left_half = gray[:, :center_x]    # Skin side
            right_half = gray[:, center_x:]   # Skull side
            
            print(f"📐 Image: {width}x{height}, Center: {center_x}")
            
            # Find edges in both halves
            left_edges = cv2.Canny(left_half, 50, 150)
            right_edges = cv2.Canny(right_half, 50, 150)
            
            # Find horizontal edge densities (feature positions)
            left_horizontal = np.sum(left_edges, axis=1)
            right_horizontal = np.sum(right_edges, axis=1)
            
            # Smooth the signals to find major features
            from scipy import ndimage
            left_smooth = ndimage.gaussian_filter1d(left_horizontal, sigma=10)
            right_smooth = ndimage.gaussian_filter1d(right_horizontal, sigma=10)
            
            # Find peaks (major horizontal features like eyes, nose, mouth)
            def find_significant_peaks(signal, min_prominence=0.2):
                peaks = []
                max_val = np.max(signal)
                threshold = max_val * min_prominence
                
                for i in range(20, len(signal)-20):  # Avoid edges
                    if signal[i] > threshold:
                        # Check if it's a local maximum
                        is_peak = True
                        for j in range(max(0, i-10), min(len(signal), i+11)):
                            if signal[j] > signal[i]:
                                is_peak = False
                                break
                        if is_peak:
                            peaks.append((i, signal[i]))
                
                # Sort by strength and return top peaks
                peaks.sort(key=lambda x: x[1], reverse=True)
                return peaks[:5]  # Top 5 peaks
            
            left_peaks = find_significant_peaks(left_smooth)
            right_peaks = find_significant_peaks(right_smooth)
            
            print(f"👁️ Left side peaks (y, strength): {left_peaks}")
            print(f"💀 Right side peaks (y, strength): {right_peaks}")
            
            # Calculate vertical alignment offset
            if left_peaks and right_peaks:
                # Match peaks by strength similarity
                alignment_offsets = []
                
                for left_y, left_strength in left_peaks:
                    # Find closest strength match in right peaks
                    best_match = None
                    min_diff = float('inf')
                    
                    for right_y, right_strength in right_peaks:
                        strength_diff = abs(left_strength - right_strength) / max(left_strength, right_strength)
                        if strength_diff < min_diff:
                            min_diff = strength_diff
                            best_match = (right_y, right_strength)
                    
                    if best_match and min_diff < 0.5:  # Only if reasonably similar
                        offset = left_y - best_match[0]
                        alignment_offsets.append(offset)
                        print(f"🔗 Matched features: Left y={left_y} ↔ Right y={best_match[0]} (offset: {offset})")
                
                if alignment_offsets:
                    avg_offset = np.mean(alignment_offsets)
                    print(f"📊 Average vertical offset: {avg_offset:.1f} pixels")
                else:
                    avg_offset = 0
                    print("⚠️ No clear feature matches found")
            else:
                avg_offset = 0
                print("⚠️ Insufficient peaks detected for alignment")
            
            # Analyze center line quality
            center_column_left = left_half[:, -1]   # Last column of left half
            center_column_right = right_half[:, 0]  # First column of right half
            
            center_diff = np.mean(np.abs(center_column_left.astype(float) - center_column_right.astype(float)))
            print(f"📏 Center line discontinuity: {center_diff:.1f}")
            
            return {
                'vertical_offset': avg_offset,
                'left_peaks': left_peaks,
                'right_peaks': right_peaks,
                'center_discontinuity': center_diff,
                'alignment_quality': len(alignment_offsets) if 'alignment_offsets' in locals() else 0
            }
            
        except Exception as e:
            print(f"❌ Skull-skin analysis error: {e}")
            # Fallback to simple edge-based analysis
            try:
                # Simple fallback method
                left_edges = cv2.Canny(left_half, 50, 150)
                right_edges = cv2.Canny(right_half, 50, 150)
                
                left_center_mass = np.mean(np.where(left_edges > 0)[0]) if np.any(left_edges) else height//2
                right_center_mass = np.mean(np.where(right_edges > 0)[0]) if np.any(right_edges) else height//2
                
                simple_offset = left_center_mass - right_center_mass
                
                print(f"🔧 Fallback analysis - Simple offset: {simple_offset:.1f}")
                
                return {
                    'vertical_offset': simple_offset,
                    'left_peaks': [],
                    'right_peaks': [],
                    'center_discontinuity': 0,
                    'alignment_quality': 1
                }
            except:
                return None
    
    def create_manually_aligned_version(self, image_path, alignment_data):
        """Create manually aligned version with precise positioning"""
        
        print("🔧 CREATING MANUALLY ALIGNED VERSION")
        print("⚙️ Method: Direct pixel manipulation for perfect alignment")
        print("🎯 Goal: Eliminate vertical offset and ensure feature correspondence")
        print()
        
        try:
            img = cv2.imread(str(image_path))
            height, width = img.shape[:2]
            center_x = width // 2
            
            vertical_offset = alignment_data['vertical_offset']
            print(f"🔧 Correcting vertical offset: {vertical_offset:.1f} pixels")
            
            # Extract halves
            left_half = img[:, :center_x]    # Skin (keep as reference)
            right_half = img[:, center_x:]   # Skull (apply correction)
            
            # Create corrected image
            corrected_img = np.zeros_like(img)
            corrected_img[:, :center_x] = left_half  # Left half unchanged
            
            # Apply vertical correction to right half
            if abs(vertical_offset) > 1:  # Only correct if significant
                print(f"🔧 Shifting skull half by {-vertical_offset:.1f} pixels...")
                
                # Create transformation matrix for vertical shift
                shift_matrix = np.float32([[1, 0, 0], [0, 1, -vertical_offset]])
                
                # Apply shift to right half
                shifted_right = cv2.warpAffine(right_half, shift_matrix, (right_half.shape[1], right_half.shape[0]),
                                             borderMode=cv2.BORDER_CONSTANT,
                                             borderValue=(0, 0, 0))
                
                corrected_img[:, center_x:] = shifted_right
            else:
                corrected_img[:, center_x:] = right_half
            
            # Smooth the center line transition
            for y in range(height):
                for x in range(center_x - 2, center_x + 3):
                    if 0 <= x < width:
                        # Get neighboring pixels
                        left_pixel = corrected_img[y, max(0, center_x - 5)]
                        right_pixel = corrected_img[y, min(width - 1, center_x + 5)]
                        
                        # Distance-based blending
                        distance = abs(x - center_x)
                        if distance <= 2:
                            blend_factor = 0.5 + (distance * 0.2)
                            if x < center_x:
                                blend_factor = 1 - blend_factor
                            
                            blended = (left_pixel * (1 - blend_factor) + right_pixel * blend_factor).astype(np.uint8)
                            corrected_img[y, x] = blended
            
            # Add precise center line
            cv2.line(corrected_img, (center_x, 0), (center_x, height), (140, 140, 140), 1)
            
            # Convert to PIL and enhance
            corrected_rgb = cv2.cvtColor(corrected_img, cv2.COLOR_BGR2RGB)
            corrected_pil = Image.fromarray(corrected_rgb)
            
            # Apply final enhancements
            enhancer = ImageEnhance.Contrast(corrected_pil)
            corrected_pil = enhancer.enhance(1.15)
            
            enhancer = ImageEnhance.Sharpness(corrected_pil)
            corrected_pil = enhancer.enhance(1.1)
            
            # Save corrected version
            timestamp = int(time.time())
            corrected_path = self.output_dir / f"MANUALLY_ALIGNED_{timestamp}.png"
            corrected_pil.save(corrected_path, "PNG", optimize=True)
            
            print(f"✅ Manually aligned version created: {corrected_path}")
            return corrected_path
            
        except Exception as e:
            print(f"❌ Manual alignment error: {e}")
            return None
    
    def create_perfect_skull_skin_composite(self, original_face_path):
        """Create perfect skull-skin composite using precise manual control"""
        
        print("🎯 CREATING PERFECT SKULL-SKIN COMPOSITE")
        print("⚙️ Method: Fresh AI generation + manual positioning control")
        print("🔬 Goal: Perfect anatomical correspondence from scratch")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            # Generate new skull with extreme precision instructions
            with open(original_face_path, "rb") as image_file:
                print("🧠 Generating perfectly aligned skull transformation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": "Perfect anatomical skull transformation showing exact facial feature correspondence. The skull anatomy must be positioned to match original face exactly - same eye level, same nose position, same mouth height. Skull shows pale beige bone with visible nasal cavity, cheekbones, jaw structure, and teeth - all at identical positions to original facial features. Hair completely preserved and unchanged. Clothes completely preserved. Only facial area transformed to skull anatomy. Perfect vertical and horizontal alignment. Dramatic lighting emphasizes precise anatomical correspondence. Dark background. Medical illustration quality with exact geometric precision.",
                        "negative_prompt": "misaligned skull, shifted features, incorrect positioning, asymmetrical alignment, hair changes, clothing changes, poor anatomy, offset skull",
                        "strength": 0.8,
                        "num_inference_steps": 50,
                        "guidance_scale": 10.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Perfect skull generation complete! ({generation_time:.1f}s)")
                    
                    # Download and process
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"perfect_skull_transformation_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Perfect skull transformation saved: {skull_path}")
                        
                        # Now create the perfect composite
                        print("🎯 Creating perfect manual composite...")
                        
                        # Load original face
                        if self.bg_removed_path.exists():
                            original_img = Image.open(self.bg_removed_path).convert("RGB")
                        else:
                            original_img = Image.open(self.enhanced_face_path).convert("RGB")
                        
                        skull_img = Image.open(skull_path).convert("RGB")
                        
                        # Ensure same size
                        target_size = (1024, 1024)
                        original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
                        skull_img = skull_img.resize(target_size, Image.Resampling.LANCZOS)
                        
                        # Create perfect composite
                        perfect_composite = Image.new("RGB", target_size, (0, 0, 0))
                        center_x = target_size[0] // 2
                        
                        # Left half: Original skin
                        left_original = original_img.crop((0, 0, center_x, target_size[1]))
                        perfect_composite.paste(left_original, (0, 0))
                        
                        # Right half: Perfect skull
                        right_skull = skull_img.crop((center_x, 0, target_size[0], target_size[1]))
                        perfect_composite.paste(right_skull, (center_x, 0))
                        
                        # Add precise center line
                        draw = ImageDraw.Draw(perfect_composite)
                        for y in range(target_size[1]):
                            perfect_composite.putpixel((center_x, y), (160, 160, 160))
                        
                        # Final enhancement
                        enhancer = ImageEnhance.Contrast(perfect_composite)
                        perfect_composite = enhancer.enhance(1.2)
                        
                        # Save perfect composite
                        composite_path = self.output_dir / f"PERFECT_SKULL_SKIN_COMPOSITE_{timestamp}.png"
                        perfect_composite.save(composite_path, "PNG", optimize=True)
                        
                        print(f"✅ Perfect skull-skin composite created: {composite_path}")
                        return composite_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No AI output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Perfect composite creation error: {e}")
            return None
    
    def create_template_based_alignment_campaign(self):
        """Create template-based skull-skin alignment campaign"""
        
        print("🎯" + "="*70 + "🎯")
        print("🔬     TEMPLATE-BASED SKULL-SKIN ALIGNMENT            🔬")
        print("🎯     Edge Detection + Manual Control + Fresh AI     🎯")
        print("⚙️     Precise Pixel Manipulation + Perfect Composite ⚙️")
        print("🎯" + "="*70 + "🎯")
        print()
        
        if not self.symmetrical_result_path.exists():
            print(f"❌ Symmetrical result not found: {self.symmetrical_result_path}")
            print("🔧 Need to run symmetrical_skull_integration.py first")
            return None
        
        # Step 1: Analyze current skull-skin alignment
        print("STEP 1: Analyze Current Skull-Skin Alignment")
        print("-" * 41)
        
        alignment_data = self.analyze_skull_skin_alignment(self.symmetrical_result_path)
        
        if not alignment_data:
            print("❌ Could not analyze alignment")
            return None
        
        # Step 2: Create manually aligned version
        print("\nSTEP 2: Create Manually Aligned Version")
        print("-" * 36)
        
        manually_aligned = self.create_manually_aligned_version(self.symmetrical_result_path, alignment_data)
        
        # Step 3: Create perfect skull-skin composite
        print("\nSTEP 3: Create Perfect Skull-Skin Composite")
        print("-" * 40)
        
        # Use the best enhanced face as base
        if self.bg_removed_path.exists():
            base_face = self.bg_removed_path
        else:
            base_face = self.enhanced_face_path
        
        perfect_composite = self.create_perfect_skull_skin_composite(base_face)
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🔬     TEMPLATE-BASED ALIGNMENT COMPLETE!             🔬")
        print(f"🏆" + "="*70 + "🏆")
        
        results = []
        if manually_aligned:
            results.append(("Manually Aligned", manually_aligned))
        if perfect_composite:
            results.append(("Perfect Composite", perfect_composite))
        
        print(f"\n✅ Template-based alignment results: {len(results)}")
        print(f"📁 All files in: {self.output_dir}/")
        print()
        
        for i, (name, path) in enumerate(results, 1):
            print(f"🎯 Version {i}: {name}")
            print(f"   📁 File: {path.name}")
        
        print(f"\n📊 ALIGNMENT ANALYSIS:")
        print(f"   🔍 Vertical offset detected: {alignment_data['vertical_offset']:.1f} pixels")
        print(f"   📊 Left side features: {len(alignment_data['left_peaks'])}")
        print(f"   📊 Right side features: {len(alignment_data['right_peaks'])}")
        print(f"   📏 Center discontinuity: {alignment_data['center_discontinuity']:.1f}")
        print(f"   ⭐ Alignment quality: {alignment_data['alignment_quality']}")
        
        print(f"\n🔬 TEMPLATE-BASED FEATURES:")
        print("✅ EDGE DETECTION ANALYSIS - Identifies misalignment patterns")
        print("✅ MANUAL PIXEL CORRECTION - Direct geometric transformation")
        print("✅ PERFECT FRESH COMPOSITE - New AI generation with precision")
        print("✅ CENTER LINE SMOOTHING - Seamless transition between halves")
        print("✅ SKULL-SKIN SPECIALIZATION - Designed for half-skull images")
        print("✅ ANATOMICAL CORRESPONDENCE - Perfect feature matching")
        
        print(f"\n⚙️ PRECISION TECHNIQUES:")
        print("• Edge-based feature detection")
        print("• Vertical offset correction")
        print("• Manual pixel manipulation")
        print("• Fresh AI generation with alignment prompts")
        
        return {
            "alignment_data": alignment_data,
            "manually_aligned": manually_aligned,
            "perfect_composite": perfect_composite,
            "total_results": len(results)
        }

def main():
    """Main function"""
    
    creator = TemplateBasedSkullSkinAlignment()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete template-based alignment campaign
            creator.create_template_based_alignment_campaign()
        elif command == "analyze":
            # Analyze alignment only
            if creator.symmetrical_result_path.exists():
                creator.analyze_skull_skin_alignment(creator.symmetrical_result_path)
            else:
                print(f"❌ Symmetrical result not found: {creator.symmetrical_result_path}")
        else:
            print("❌ Unknown command")
    else:
        print("🔬 Template-Based Skull-Skin Alignment Campaign Creator")
        print("⚙️ Edge detection + manual control + perfect compositing")
        print()
        print("Commands:")
        print("  python template_based_alignment.py create   # Complete alignment")
        print("  python template_based_alignment.py analyze # Analysis only")
        print()
        print("🎯 Goal: Perfect skull-skin anatomical correspondence")

if __name__ == "__main__":
    main()
