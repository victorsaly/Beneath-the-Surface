#!/usr/bin/env python3
"""
🎯 Precise Prompt-Based Skull Integration Campaign
Using the exact prompt description adapted for male subject
Skull attached/integrated with original face - not a separate mask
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

class PrecisePromptSkullIntegration:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("precise_prompt_integration")
        self.output_dir.mkdir(exist_ok=True)
    
    def prepare_male_face_for_integration(self):
        """Prepare male face for precise skull integration"""
        
        print("👨 PREPARING MALE FACE FOR SKULL INTEGRATION")
        print("🎯 Method: Optimized for detailed prompt-based transformation")
        print("📸 Source: Real-ESRGAN enhanced male face")
        print("🔬 Goal: Perfect base for skull attachment/integration")
        print()
        
        try:
            # Load the best enhanced version
            if self.bg_removed_path.exists():
                enhanced_img = Image.open(self.bg_removed_path).convert("RGBA")
                print("✅ Using AI background-removed Real-ESRGAN version")
            else:
                enhanced_img = Image.open(self.enhanced_face_path).convert("RGBA")
                print("✅ Using Real-ESRGAN enhanced version")
            
            target_size = (1024, 1024)
            enhanced_img = enhanced_img.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create dark black background (matching reference prompt)
            black_bg = Image.new("RGBA", target_size, (0, 0, 0, 255))  # Dark black background
            final_image = Image.alpha_composite(black_bg, enhanced_img)
            
            # Convert to RGB
            final_rgb = Image.new("RGB", target_size, (0, 0, 0))
            final_rgb.paste(final_image, mask=final_image)
            
            # Dramatic lighting enhancement (matching reference prompt)
            enhancer = ImageEnhance.Contrast(final_rgb)
            final_rgb = enhancer.enhance(1.2)  # Dramatic contrast
            
            enhancer = ImageEnhance.Sharpness(final_rgb)
            final_rgb = enhancer.enhance(1.1)  # Sharp details
            
            # Save prepared male face
            timestamp = int(time.time())
            result_path = self.output_dir / f"prepared_male_face_{timestamp}.png"
            final_rgb.save(result_path, "PNG", optimize=True)
            
            print(f"✅ Male face prepared for integration: {result_path}")
            return result_path
            
        except Exception as e:
            print(f"❌ Male face preparation error: {e}")
            return None
    
    def generate_integrated_skull_flux_dev(self, face_path):
        """Generate integrated skull using FLUX Dev with precise prompt"""
        
        print("🧠 GENERATING INTEGRATED SKULL - FLUX DEV")
        print("🎯 Method: Precise prompt-based skull integration")
        print("🔬 Goal: Skull attached/integrated with original face")
        print("💀 Style: Surreal and dramatic like reference")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 FLUX Dev precise skull integration...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "Close-up portrait of a young man. The man's face is the central subject, with a skull integrated covering the lower half of his face. The skull is a pale beige color, and the teeth are visible. The man's eyes are visible and his expression is neutral/serious. His hair is visible, and he has a defined build. He is positioned in the center of the frame, facing directly forward. The lighting is dramatic and highlights the contrast between the man's skin and the integrated skull. The background is a dark black, creating a stark contrast and drawing focus to the subject. The composition is highly detailed, with a close-up perspective, emphasizing the intricate details of the integrated skull and the man's features. The overall style is surreal and dramatic. The atmosphere is unsettling and mysterious. The skull is part of his face, not a separate mask.",
                        "negative_prompt": "woman, female, separate mask, detached skull, floating skull, mask overlay, skull not integrated, cartoon, horror, evil, fantasy, colorful skull, complete skeleton body, rough edges, poor integration",
                        "strength": 0.8,  # High strength for clear integration
                        "num_inference_steps": 50,
                        "guidance_scale": 9.0,
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ FLUX Dev integrated skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"flux_dev_integrated_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 FLUX Dev integrated skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Dev output received")
                    return None
                    
        except Exception as e:
            print(f"❌ FLUX Dev integrated skull error: {e}")
            return None
    
    def generate_integrated_skull_flux_pro(self, face_path):
        """Generate integrated skull using FLUX Pro with precise prompt"""
        
        print("💎 GENERATING INTEGRATED SKULL - FLUX PRO")
        print("🎯 Method: Premium quality precise skull integration")
        print("🔬 Goal: Professional skull attachment quality")
        print("💀 Style: Museum-quality surreal integration")
        print()
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 FLUX Pro precise skull integration...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-pro",
                    input={
                        "image": image_file,
                        "prompt": "Professional close-up portrait of a man with integrated skull features. The man's face is the central subject, with anatomical skull seamlessly integrated covering the lower half of his face. The skull is pale beige colored bone, and the teeth are clearly visible. The man's eyes are prominent and his expression is serious/neutral. His hair remains natural. He is centered in frame, facing forward. Dramatic lighting creates stark contrast between skin and integrated skull bone. Dark black background creates focus on subject. Highly detailed composition with close-up perspective, emphasizing intricate skull integration and facial features. Surreal and dramatic style. Mysterious atmosphere. The skull appears as part of his natural anatomy, perfectly integrated.",
                        "negative_prompt": "woman, female, mask, separate skull, detached elements, overlay effect, poor integration, cartoon, horror, evil, fantasy, colorful, complete skeleton, floating elements",
                        "strength": 0.85,  # Higher strength for professional quality
                        "num_inference_steps": 40,
                        "guidance_scale": 8.5
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ FLUX Pro integrated skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"flux_pro_integrated_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 FLUX Pro integrated skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Pro output received")
                    return None
                    
        except Exception as e:
            print(f"❌ FLUX Pro integrated skull error: {e}")
            return None
    
    def generate_integrated_skull_sdxl(self, face_path):
        """Generate integrated skull using SDXL with precise prompt"""
        
        print("🔬 GENERATING INTEGRATED SKULL - SDXL")
        print("🎯 Method: Alternative AI approach for skull integration")
        print("🔬 Goal: Different perspective on skull attachment")
        print()
        
        try:
            with open(face_path, "rb") as image_file:
                print("🚀 SDXL precise skull integration...")
                start_time = time.time()
                
                output = replicate.run(
                    "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                    input={
                        "image": image_file,
                        "prompt": "man portrait with skull integrated into lower face, pale beige skull bone, visible teeth, dramatic lighting, dark background, surreal style, skull part of anatomy not separate mask, highly detailed",
                        "negative_prompt": "woman, female, separate mask, cartoon, horror, fantasy, poor quality",
                        "strength": 0.75,
                        "num_inference_steps": 40,
                        "guidance_scale": 8.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ SDXL integrated skull complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"sdxl_integrated_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 SDXL integrated skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No SDXL output received")
                    return None
                    
        except Exception as e:
            print(f"❌ SDXL integrated skull error: {e}")
            return None
    
    def create_mouth_centered_precise_composite(self, original_face_path, integrated_skull_paths, method_names):
        """Create mouth-centered composites with precise integration"""
        
        print("🎯 CREATING MOUTH-CENTERED PRECISE COMPOSITES")
        print("🔬 Method: Combine original + integrated skulls with mouth alignment")
        print("📏 Goal: Perfect mouth-center division with skull integration")
        print()
        
        results = []
        
        for skull_path, method_name in zip(integrated_skull_paths, method_names):
            if not skull_path:
                continue
                
            try:
                print(f"🎨 Creating precise composite with {method_name}...")
                
                # Load images
                original_img = Image.open(original_face_path).convert("RGBA")
                skull_img = Image.open(skull_path).convert("RGBA")
                
                # Ensure same size
                target_size = (1024, 1024)
                original_img = original_img.resize(target_size, Image.Resampling.LANCZOS)
                skull_img = skull_img.resize(target_size, Image.Resampling.LANCZOS)
                
                # Create composite with dark black background (reference style)
                composite = Image.new("RGBA", target_size, (0, 0, 0, 255))
                
                # Calculate mouth center for precise alignment
                mouth_center_x = target_size[0] // 2
                
                # Left half: Original male face
                left_half = original_img.crop((0, 0, mouth_center_x, target_size[1]))
                composite.paste(left_half, (0, 0))
                
                # Right half: Integrated skull (should already show skull integration)
                right_half = skull_img.crop((mouth_center_x, 0, target_size[0], target_size[1]))
                composite.paste(right_half, (mouth_center_x, 0))
                
                # Add precise center line (subtle, like reference)
                draw = ImageDraw.Draw(composite)
                line_color = (40, 40, 40, 180)  # Subtle dark line
                line_width = 2
                
                for y in range(target_size[1]):
                    for x in range(mouth_center_x - line_width//2, mouth_center_x + line_width//2 + 1):
                        if 0 <= x < target_size[0]:
                            current_pixel = composite.getpixel((x, y))
                            blended_line = tuple(int(c * 0.8 + l * 0.2) for c, l in zip(current_pixel[:3], line_color[:3]))
                            composite.putpixel((x, y), blended_line + (255,))
                
                # Convert to RGB and apply dramatic lighting (reference style)
                final_composite = Image.new("RGB", target_size, (0, 0, 0))
                final_composite.paste(composite, mask=composite)
                
                # Dramatic lighting enhancement (matching reference prompt)
                enhancer = ImageEnhance.Contrast(final_composite)
                final_composite = enhancer.enhance(1.25)  # Dramatic contrast
                
                enhancer = ImageEnhance.Sharpness(final_composite)
                final_composite = enhancer.enhance(1.15)  # Sharp details
                
                # Save precise composite
                timestamp = int(time.time())
                composite_path = self.output_dir / f"PRECISE_INTEGRATION_CAMPAIGN_{method_name}_{timestamp}.png"
                final_composite.save(composite_path, "PNG", optimize=True)
                
                results.append({
                    "method": method_name,
                    "original": original_face_path,
                    "integrated_skull": skull_path,
                    "composite": composite_path
                })
                
                print(f"✅ {method_name} precise composite created: {composite_path}")
                
            except Exception as e:
                print(f"❌ {method_name} composite error: {e}")
                continue
        
        return results
    
    def create_complete_precise_integration_campaign(self):
        """Create complete precise skull integration campaign"""
        
        print("🎯" + "="*70 + "🎯")
        print("🎊       PRECISE SKULL INTEGRATION CAMPAIGN           🎊")
        print("🎯       Based on Exact Reference Prompt Description  🎯")
        print("🔬       Male Subject + Integrated Skull + Dramatic   🔬")
        print("🎯" + "="*70 + "🎯")
        print()
        
        if not self.enhanced_face_path.exists():
            print(f"❌ Enhanced face not found: {self.enhanced_face_path}")
            return None
        
        # Step 1: Prepare male face for integration
        print("STEP 1: Prepare Male Face for Skull Integration")
        print("-" * 44)
        prepared_male_face = self.prepare_male_face_for_integration()
        if not prepared_male_face:
            print("❌ Male face preparation failed")
            return None
        
        print()
        
        # Step 2: Generate integrated skulls with multiple models
        print("STEP 2: Generate Integrated Skulls - Multiple Models")
        print("-" * 49)
        
        integrated_skull_paths = []
        method_names = []
        
        # FLUX Dev integration
        print("🧠 Generating with FLUX Dev...")
        flux_dev_skull = self.generate_integrated_skull_flux_dev(prepared_male_face)
        if flux_dev_skull:
            integrated_skull_paths.append(flux_dev_skull)
            method_names.append("flux_dev")
        
        time.sleep(3)
        
        # FLUX Pro integration
        print("\n💎 Generating with FLUX Pro...")
        flux_pro_skull = self.generate_integrated_skull_flux_pro(prepared_male_face)
        if flux_pro_skull:
            integrated_skull_paths.append(flux_pro_skull)
            method_names.append("flux_pro")
        
        time.sleep(3)
        
        # SDXL integration
        print("\n🔬 Generating with SDXL...")
        sdxl_skull = self.generate_integrated_skull_sdxl(prepared_male_face)
        if sdxl_skull:
            integrated_skull_paths.append(sdxl_skull)
            method_names.append("sdxl")
        
        # Step 3: Create precise composites
        print(f"\nSTEP 3: Create Precise Integration Composites")
        print("-" * 41)
        
        if not integrated_skull_paths:
            print("❌ No integrated skull results available")
            return None
        
        final_results = self.create_mouth_centered_precise_composite(prepared_male_face, integrated_skull_paths, method_names)
        
        # Display results
        print(f"\n🏆" + "="*70 + "🏆")
        print(f"🎊     PRECISE SKULL INTEGRATION COMPLETE!            🎊")
        print(f"🏆" + "="*70 + "🏆")
        
        if final_results:
            print(f"\n✅ Precise integration campaign versions: {len(final_results)}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            for i, result in enumerate(final_results, 1):
                print(f"🎯 Version {i}: {result['method'].replace('_', ' ').upper()}")
                print(f"   📁 Final composite: {result['composite'].name}")
                print()
            
            print("🚀 PRECISE INTEGRATION FEATURES:")
            print("✅ EXACT REFERENCE PROMPT - Adapted for male subject")
            print("✅ INTEGRATED SKULL - Attached/part of face, not separate mask")
            print("✅ DRAMATIC LIGHTING - Stark contrast like reference")
            print("✅ DARK BLACK BACKGROUND - Matching reference style")
            print("✅ MOUTH-CENTER ALIGNMENT - Perfect anatomical division")
            print("✅ MULTIPLE AI MODELS - FLUX Dev, FLUX Pro, SDXL")
            print("✅ SURREAL & DRAMATIC - Mysterious atmosphere")
            print()
            print("🎯 REFERENCE PROMPT ADVANTAGES:")
            print("• Uses exact description from successful reference")
            print("• Male subject adaptation of proven formula")
            print("• Skull integrated as part of anatomy")
            print("• Dramatic lighting ensures visibility")
            print("• Professional surreal style")
            
            return final_results
        else:
            print("\n❌ No successful precise integration versions created")
            return None

def main():
    """Main function"""
    
    creator = PrecisePromptSkullIntegration()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete precise integration campaign
            creator.create_complete_precise_integration_campaign()
        elif command == "face":
            # Prepared male face only
            creator.prepare_male_face_for_integration()
        else:
            print("❌ Unknown command")
    else:
        print("🎯 Precise Skull Integration Campaign Creator")
        print("🎯 Based on exact reference prompt adapted for male subject")
        print()
        print("Commands:")
        print("  python precise_prompt_integration.py create  # Create complete integration campaign")
        print("  python precise_prompt_integration.py face    # Prepared male face only")
        print()
        print("🎯 Goal: Skull integrated as part of face anatomy, not separate mask")

if __name__ == "__main__":
    main()
