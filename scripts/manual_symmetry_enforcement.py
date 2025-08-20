#!/usr/bin/env python3
"""
🎯 Manual Symmetry Enforcement System
Physically enforces perfect left/right symmetry by mirroring one half
Guarantees identical skin-skull balance on both sides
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
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np

class ManualSymmetryEnforcement:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.standard_result_path = Path("symmetrical_skull_integration/SYMMETRICAL_SKULL_CAMPAIGN_standard_symmetrical_1755644388.png")
        self.output_dir = Path("manual_symmetry_enforcement")
        self.output_dir.mkdir(exist_ok=True)
    
    def enforce_perfect_left_right_symmetry(self, image_path, method_name="manual"):
        """Manually enforce perfect left/right symmetry by mirroring one half"""
        
        print("⚖️ ENFORCING PERFECT LEFT/RIGHT SYMMETRY")
        print("🎯 Method: Physical half-mirroring for guaranteed symmetry")
        print("🔧 Process: Take one half, mirror to other half")
        print("💀 Goal: Identical skin-skull balance on both sides")
        print()
        
        try:
            # Load the image
            img = Image.open(image_path).convert("RGB")
            width, height = img.size
            
            print(f"📸 Processing image: {width}x{height}")
            
            # Calculate exact center
            center_x = width // 2
            
            # Create multiple symmetry versions
            results = []
            
            # VERSION 1: Mirror LEFT half to RIGHT (preserves original left side)
            print("🔄 Creating LEFT→RIGHT mirror symmetry...")
            left_to_right = img.copy()
            
            # Take left half
            left_half = img.crop((0, 0, center_x, height))
            
            # Mirror it horizontally
            mirrored_left = left_half.transpose(Image.FLIP_LEFT_RIGHT)
            
            # Paste to right side
            left_to_right.paste(mirrored_left, (center_x, 0))
            
            # Save LEFT→RIGHT version
            timestamp = int(time.time())
            left_right_path = self.output_dir / f"PERFECT_SYMMETRY_LEFT_TO_RIGHT_{method_name}_{timestamp}.png"
            left_to_right.save(left_right_path, "PNG", optimize=True)
            
            results.append({
                "type": "LEFT_TO_RIGHT",
                "description": "Original left side mirrored to right side",
                "path": left_right_path
            })
            
            print(f"✅ LEFT→RIGHT symmetry saved: {left_right_path}")
            
            # VERSION 2: Mirror RIGHT half to LEFT (preserves original right side)
            print("🔄 Creating RIGHT→LEFT mirror symmetry...")
            right_to_left = img.copy()
            
            # Take right half
            right_half = img.crop((center_x, 0, width, height))
            
            # Mirror it horizontally
            mirrored_right = right_half.transpose(Image.FLIP_LEFT_RIGHT)
            
            # Paste to left side
            right_to_left.paste(mirrored_right, (0, 0))
            
            # Save RIGHT→LEFT version
            right_left_path = self.output_dir / f"PERFECT_SYMMETRY_RIGHT_TO_LEFT_{method_name}_{timestamp}.png"
            right_to_left.save(right_left_path, "PNG", optimize=True)
            
            results.append({
                "type": "RIGHT_TO_LEFT",
                "description": "Original right side mirrored to left side",
                "path": right_left_path
            })
            
            print(f"✅ RIGHT→LEFT symmetry saved: {right_left_path}")
            
            # VERSION 3: BEST HALF selection (analyze which half has better skull visibility)
            print("🔍 Analyzing which half has better skull visibility...")
            
            # Convert to grayscale for analysis
            left_gray = left_half.convert("L")
            right_gray = right_half.convert("L")
            
            # Calculate contrast/variation in each half (higher = more skull detail)
            left_array = np.array(left_gray)
            right_array = np.array(right_gray)
            
            left_variation = np.std(left_array)
            right_variation = np.std(right_array)
            
            print(f"📊 Left half variation: {left_variation:.2f}")
            print(f"📊 Right half variation: {right_variation:.2f}")
            
            if left_variation > right_variation:
                best_symmetry = left_to_right.copy()
                best_description = "Left half (better skull detail) mirrored to right"
                best_half = "LEFT"
            else:
                best_symmetry = right_to_left.copy()
                best_description = "Right half (better skull detail) mirrored to left"
                best_half = "RIGHT"
            
            # Save BEST version
            best_path = self.output_dir / f"PERFECT_SYMMETRY_BEST_HALF_{method_name}_{timestamp}.png"
            best_symmetry.save(best_path, "PNG", optimize=True)
            
            results.append({
                "type": f"BEST_HALF_{best_half}",
                "description": best_description,
                "path": best_path
            })
            
            print(f"✅ BEST HALF symmetry saved: {best_path}")
            print(f"🏆 Best half selected: {best_half} (variation: {left_variation if best_half == 'LEFT' else right_variation:.2f})")
            
            return results
            
        except Exception as e:
            print(f"❌ Manual symmetry enforcement error: {e}")
            return None
    
    def create_enhanced_symmetrical_campaign(self, symmetry_results):
        """Create enhanced campaign versions from symmetrical results"""
        
        print("\n🚀 CREATING ENHANCED SYMMETRICAL CAMPAIGNS")
        print("🎯 Method: Perfect symmetry + Enhanced contrast")
        print("💀 Goal: Maximum skull visibility with perfect balance")
        print()
        
        enhanced_results = []
        
        for result in symmetry_results:
            try:
                print(f"✨ Enhancing {result['type']} version...")
                
                # Load symmetrical image
                sym_img = Image.open(result['path']).convert("RGB")
                
                # Apply dramatic enhancements for skull visibility
                enhanced = sym_img.copy()
                
                # Contrast enhancement
                enhancer = ImageEnhance.Contrast(enhanced)
                enhanced = enhancer.enhance(1.4)  # Strong contrast
                
                # Sharpness enhancement
                enhancer = ImageEnhance.Sharpness(enhanced)
                enhanced = enhancer.enhance(1.3)  # Sharp details
                
                # Brightness adjustment for skull visibility
                enhancer = ImageEnhance.Brightness(enhanced)
                enhanced = enhancer.enhance(1.1)  # Slight brightness boost
                
                # Color saturation for dramatic effect
                enhancer = ImageEnhance.Color(enhanced)
                enhanced = enhancer.enhance(1.2)  # Enhanced colors
                
                # Save enhanced version
                timestamp = int(time.time())
                enhanced_path = self.output_dir / f"ENHANCED_CAMPAIGN_{result['type']}_{timestamp}.png"
                enhanced.save(enhanced_path, "PNG", optimize=True)
                
                enhanced_results.append({
                    "original_type": result['type'],
                    "description": f"Enhanced {result['description']}",
                    "original_path": result['path'],
                    "enhanced_path": enhanced_path
                })
                
                print(f"✅ Enhanced {result['type']}: {enhanced_path}")
                
            except Exception as e:
                print(f"❌ Enhancement error for {result['type']}: {e}")
                continue
        
        return enhanced_results
    
    def create_perfect_half_skull_campaign(self, original_face_path):
        """Create perfect half-skull campaign using manual symmetry control"""
        
        print("💀 CREATING PERFECT HALF-SKULL CAMPAIGN")
        print("🎯 Method: Manual left/right control with perfect symmetry")
        print("🔧 Process: Original left + Skull right + Perfect mirroring")
        print()
        
        try:
            # Load original face
            if self.bg_removed_path.exists():
                original_img = Image.open(self.bg_removed_path).convert("RGBA")
                print("✅ Using background-removed original")
            else:
                original_img = Image.open(self.enhanced_face_path).convert("RGBA")
                print("✅ Using enhanced original")
            
            # Resize and prepare
            target_size = (1024, 1024)
            original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create dark background
            dark_bg = Image.new("RGBA", target_size, (0, 0, 0, 255))
            original_composite = Image.alpha_composite(dark_bg, original_img)
            original_rgb = Image.new("RGB", target_size, (0, 0, 0))
            original_rgb.paste(original_composite, mask=original_composite)
            
            # Generate skull transformation for right half only
            print("🧠 Generating skull transformation for perfect half-split...")
            
            with open(original_face_path, "rb") as image_file:
                print("🚀 FLUX Pro perfect half-skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": "Man portrait with visible skull anatomy on the right side of face only. Left side remains normal skin. Right side shows pale beige skull bone structure, nasal cavity, cheekbone, jaw, and teeth. Perfect anatomical skull detail on right facial half. Hair completely preserved. Clothes completely preserved. Sharp division between normal skin (left) and skull anatomy (right). Dramatic lighting emphasizes skull structure. Dark background. Highly detailed anatomical accuracy on skull side.",
                        "negative_prompt": "skull on left side, skull affecting hair, skull on clothes, asymmetrical skull, poor anatomy, cartoon, horror",
                        "strength": 0.85,
                        "num_inference_steps": 50,
                        "guidance_scale": 9.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Half-skull generation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        half_skull_path = self.output_dir / f"perfect_half_skull_{timestamp}.png"
                        
                        with open(half_skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Half-skull saved: {half_skull_path}")
                        
                        # Now create manually controlled perfect campaign
                        print("\n🎯 Creating manually controlled perfect campaign...")
                        
                        half_skull_img = Image.open(half_skull_path).convert("RGB")
                        half_skull_img = half_skull_img.resize(target_size, Image.Resampling.LANCZOS)
                        
                        # Create perfect half-split
                        perfect_campaign = Image.new("RGB", target_size, (0, 0, 0))
                        center_x = target_size[0] // 2
                        
                        # Left half: Original face (skin)
                        left_original = original_rgb.crop((0, 0, center_x, target_size[1]))
                        perfect_campaign.paste(left_original, (0, 0))
                        
                        # Right half: Skull from AI generation
                        right_skull = half_skull_img.crop((center_x, 0, target_size[0], target_size[1]))
                        perfect_campaign.paste(right_skull, (center_x, 0))
                        
                        # Save perfect half-skull campaign
                        perfect_campaign_path = self.output_dir / f"PERFECT_HALF_SKULL_CAMPAIGN_{timestamp}.png"
                        perfect_campaign.save(perfect_campaign_path, "PNG", optimize=True)
                        
                        print(f"✅ Perfect half-skull campaign: {perfect_campaign_path}")
                        
                        return perfect_campaign_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No AI output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Perfect half-skull campaign error: {e}")
            return None
    
    def create_complete_manual_symmetry_campaign(self):
        """Create complete manual symmetry enforcement campaign"""
        
        print("⚖️" + "="*70 + "⚖️")
        print("🎊       MANUAL SYMMETRY ENFORCEMENT CAMPAIGN         🎊")
        print("⚖️       Guaranteed Perfect Left/Right Balance        ⚖️")
        print("🔧       Physical Mirroring + AI Enhancement          🔧")
        print("⚖️" + "="*70 + "⚖️")
        print()
        
        # Check for standard symmetrical result
        if not self.standard_result_path.exists():
            print(f"❌ Standard symmetrical result not found: {self.standard_result_path}")
            print("🔧 Need to run symmetrical_skull_integration.py first")
            return None
        
        # Step 1: Enforce perfect symmetry on existing result
        print("STEP 1: Enforce Perfect Symmetry on Standard Result")
        print("-" * 48)
        
        symmetry_results = self.enforce_perfect_left_right_symmetry(
            self.standard_result_path, 
            "standard_improved"
        )
        
        if not symmetry_results:
            print("❌ Manual symmetry enforcement failed")
            return None
        
        # Step 2: Create enhanced versions
        print("\nSTEP 2: Create Enhanced Symmetrical Campaigns")
        print("-" * 42)
        
        enhanced_results = self.create_enhanced_symmetrical_campaign(symmetry_results)
        
        # Step 3: Create perfect half-skull campaign
        print("\nSTEP 3: Create Perfect Half-Skull Campaign")
        print("-" * 39)
        
        # Use the best enhanced face as base
        if self.bg_removed_path.exists():
            base_face = self.bg_removed_path
        else:
            base_face = self.enhanced_face_path
        
        perfect_half_skull = self.create_perfect_half_skull_campaign(base_face)
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊     MANUAL SYMMETRY ENFORCEMENT COMPLETE!          🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        print(f"\n✅ Manual symmetry versions: {len(symmetry_results)}")
        print(f"✅ Enhanced versions: {len(enhanced_results)}")
        print(f"✅ Perfect half-skull: {'Yes' if perfect_half_skull else 'No'}")
        print(f"📁 All files in: {self.output_dir}/")
        print()
        
        print("🎯 SYMMETRY RESULTS:")
        for i, result in enumerate(symmetry_results, 1):
            print(f"   {i}. {result['type']}: {result['description']}")
        
        print("\n✨ ENHANCED RESULTS:")
        for i, result in enumerate(enhanced_results, 1):
            print(f"   {i}. ENHANCED {result['original_type']}: {result['description']}")
        
        if perfect_half_skull:
            print(f"\n💀 PERFECT HALF-SKULL CAMPAIGN:")
            print(f"   📁 {perfect_half_skull.name}")
        
        print("\n🚀 MANUAL SYMMETRY ADVANTAGES:")
        print("✅ GUARANTEED SYMMETRY - Physical mirroring ensures perfect balance")
        print("✅ MULTIPLE OPTIONS - Left→Right, Right→Left, Best Half")
        print("✅ INTELLIGENT SELECTION - Automatically chooses better skull detail")
        print("✅ ENHANCED VERSIONS - Dramatic contrast and sharpness")
        print("✅ PERFECT HALF-SKULL - AI-generated + manual control")
        print()
        print("⚖️ NO MORE ASYMMETRY ISSUES - Physically enforced perfect balance!")
        
        return {
            "symmetry_results": symmetry_results,
            "enhanced_results": enhanced_results,
            "perfect_half_skull": perfect_half_skull
        }

def main():
    """Main function"""
    
    creator = ManualSymmetryEnforcement()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete manual symmetry campaign
            creator.create_complete_manual_symmetry_campaign()
        elif command == "symmetry":
            # Manual symmetry only
            if creator.standard_result_path.exists():
                creator.enforce_perfect_left_right_symmetry(creator.standard_result_path)
            else:
                print(f"❌ Standard result not found: {creator.standard_result_path}")
        else:
            print("❌ Unknown command")
    else:
        print("⚖️ Manual Symmetry Enforcement Campaign Creator")
        print("🔧 Physically guarantees perfect left/right balance")
        print()
        print("Commands:")
        print("  python manual_symmetry_enforcement.py create    # Complete campaign")
        print("  python manual_symmetry_enforcement.py symmetry # Symmetry only")
        print()
        print("⚖️ Goal: Guaranteed perfect symmetry through physical mirroring")

if __name__ == "__main__":
    main()
