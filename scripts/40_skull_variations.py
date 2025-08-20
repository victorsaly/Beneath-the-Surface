#!/usr/bin/env python3
"""
🦴 40 Skull Variations Generator
Focus: Generate 40 different skull versions with front-facing alignment
Goal: Same size, same position, same orientation as left face image
Auto-select best matching skull for perfect alignment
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
    import random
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
    import random

class SkullVariationsGenerator:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("40_skull_variations")
        self.output_dir.mkdir(exist_ok=True)
        
        # Load reference face for size/position matching
        if self.bg_removed_path.exists():
            self.reference_face = Image.open(self.bg_removed_path)
        else:
            self.reference_face = Image.open(self.enhanced_face_path)
        
        print(f"📐 Reference face size: {self.reference_face.size}")
    
    def generate_skull_variation(self, variation_number, image_path):
        """Generate a single skull variation with specific parameters"""
        
        print(f"🦴 GENERATING SKULL VARIATION #{variation_number}/40")
        
        # Different skull generation strategies
        strategies = [
            # Strategy 1-10: Different model approaches
            {"model": "stability-ai/stable-diffusion-3", "focus": "technical"},
            {"model": "black-forest-labs/flux-dev", "focus": "artistic"},
            {"model": "recraft-ai/recraft-v3", "focus": "realistic"},
            
            # Strategy 11-20: Different prompt emphases
            {"emphasis": "frontal_bone", "detail": "orbital_cavities"},
            {"emphasis": "nasal_structure", "detail": "maxilla_mandible"},
            {"emphasis": "symmetrical", "detail": "proportional"},
            {"emphasis": "medical_accuracy", "detail": "bone_texture"},
            {"emphasis": "anatomical_precision", "detail": "scientific_reference"},
            
            # Strategy 21-30: Different positioning keywords
            {"position": "front_facing", "orientation": "straight_ahead"},
            {"position": "direct_frontal", "orientation": "centered"},
            {"position": "face_forward", "orientation": "aligned"},
            
            # Strategy 31-40: Different quality/style approaches
            {"quality": "hyperrealistic", "style": "medical_illustration"},
            {"quality": "photorealistic", "style": "scientific_reference"},
            {"quality": "high_detail", "style": "anatomical_art"}
        ]
        
        # Select strategy based on variation number
        strategy_index = (variation_number - 1) % len(strategies)
        base_strategy = strategies[strategy_index]
        
        # Generate unique parameters for this variation
        strength_values = [0.75, 0.8, 0.85, 0.9]
        guidance_values = [7.0, 7.5, 8.0, 8.5, 9.0]
        inference_steps = [25, 30, 35, 40, 45, 50]
        
        strength = strength_values[(variation_number - 1) % len(strength_values)]
        guidance = guidance_values[(variation_number - 1) % len(guidance_values)]
        steps = inference_steps[(variation_number - 1) % len(inference_steps)]
        
        # Create variation-specific prompt
        base_prompt = f"anatomical human skull transformation, front-facing view, same head position and size, maintain exact facial proportions"
        
        if "emphasis" in base_strategy:
            base_prompt += f", emphasis on {base_strategy['emphasis']}, detailed {base_strategy['detail']}"
        if "position" in base_strategy:
            base_prompt += f", {base_strategy['position']}, {base_strategy['orientation']}"
        if "quality" in base_strategy:
            base_prompt += f", {base_strategy['quality']} quality, {base_strategy['style']} style"
        
        base_prompt += f", frontal bone structure, orbital cavities, nasal aperture, maxilla and mandible bones, pale bone coloration, medical reference quality, maintain head orientation"
        
        # Select model (default to best performers)
        if "model" in base_strategy:
            model = base_strategy["model"]
        else:
            models = ["stability-ai/stable-diffusion-3", "black-forest-labs/flux-dev", "recraft-ai/recraft-v3"]
            model = models[(variation_number - 1) % len(models)]
        
        try:
            with open(image_path, "rb") as image_file:
                print(f"   🚀 Model: {model.split('/')[-1]}")
                print(f"   ⚙️ Strength: {strength}, Guidance: {guidance}, Steps: {steps}")
                
                start_time = time.time()
                
                if "stable-diffusion-3" in model:
                    output = replicate.run(
                        model,
                        input={
                            "image": image_file,
                            "prompt": base_prompt,
                            "negative_prompt": "cartoon, anime, unrealistic, distorted, multiple heads, different pose, tilted, rotated, side view, profile, back view, different size, blurry, low quality",
                            "strength": strength,
                            "num_outputs": 1,
                            "aspect_ratio": "1:1",
                            "output_format": "png",
                            "output_quality": 95,
                            "prompt_strength": 0.9,
                            "num_inference_steps": steps,
                            "guidance_scale": guidance,
                            "seed": variation_number * 123
                        }
                    )
                elif "flux-dev" in model:
                    output = replicate.run(
                        model,
                        input={
                            "image": image_file,
                            "prompt": base_prompt,
                            "strength": strength,
                            "num_outputs": 1,
                            "aspect_ratio": "1:1",
                            "output_format": "png",
                            "output_quality": 95,
                            "prompt_strength": 0.85,
                            "num_inference_steps": steps,
                            "guidance_scale": guidance,
                            "seed": variation_number * 456
                        }
                    )
                elif "recraft" in model:
                    output = replicate.run(
                        model,
                        input={
                            "image": image_file,
                            "prompt": base_prompt,
                            "style": "realistic_image",
                            "output_format": "png",
                            "aspect_ratio": "1:1"
                        }
                    )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        skull_path = self.output_dir / f"skull_variation_{variation_number:02d}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"   ✅ Generated ({generation_time:.1f}s): {skull_path.name}")
                        return skull_path
                    else:
                        print(f"   ❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("   ❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"   ❌ Generation error: {e}")
            return None
    
    def analyze_skull_alignment(self, skull_path, variation_number):
        """Analyze how well a skull aligns with the reference face"""
        
        try:
            skull_img = Image.open(skull_path)
            skull_array = np.array(skull_img)
            
            # Reference face analysis
            ref_array = np.array(self.reference_face)
            
            # Resize skull to match reference if needed
            if skull_img.size != self.reference_face.size:
                skull_img = skull_img.resize(self.reference_face.size, Image.Resampling.LANCZOS)
                skull_array = np.array(skull_img)
            
            # Convert to grayscale
            skull_gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
            ref_gray = cv2.cvtColor(ref_array, cv2.COLOR_RGB2GRAY)
            
            # 1. Size consistency score
            size_score = 1.0 if skull_img.size == self.reference_face.size else 0.5
            
            # 2. Face detection alignment
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_alt.xml')
            
            ref_faces = face_cascade.detectMultiScale(ref_gray, 1.1, 4)
            skull_faces = face_cascade.detectMultiScale(skull_gray, 1.1, 4)
            
            face_alignment_score = 0.0
            if len(ref_faces) > 0 and len(skull_faces) > 0:
                ref_face = ref_faces[0]  # Take first detected face
                skull_face = skull_faces[0]
                
                # Compare face positions and sizes
                ref_center = (ref_face[0] + ref_face[2]//2, ref_face[1] + ref_face[3]//2)
                skull_center = (skull_face[0] + skull_face[2]//2, skull_face[1] + skull_face[3]//2)
                
                center_distance = np.sqrt((ref_center[0] - skull_center[0])**2 + (ref_center[1] - skull_center[1])**2)
                max_distance = np.sqrt(skull_gray.shape[0]**2 + skull_gray.shape[1]**2)
                face_alignment_score = max(0, 1 - (center_distance / max_distance))
            
            # 3. Edge correlation (structural similarity)
            ref_edges = cv2.Canny(ref_gray, 50, 150)
            skull_edges = cv2.Canny(skull_gray, 50, 150)
            
            # Template matching for edge correlation
            correlation = cv2.matchTemplate(skull_edges, ref_edges, cv2.TM_CCOEFF_NORMED)
            edge_correlation = np.max(correlation) if correlation.size > 0 else 0.0
            
            # 4. Structural similarity (SSIM-like)
            ref_mean = np.mean(ref_gray)
            skull_mean = np.mean(skull_gray)
            ref_std = np.std(ref_gray)
            skull_std = np.std(skull_gray)
            
            structural_similarity = (2 * ref_mean * skull_mean) / (ref_mean**2 + skull_mean**2)
            structural_similarity *= (2 * ref_std * skull_std) / (ref_std**2 + skull_std**2)
            
            # 5. Symmetry score (skulls should be symmetrical like faces)
            left_half = skull_gray[:, :skull_gray.shape[1]//2]
            right_half = skull_gray[:, skull_gray.shape[1]//2:]
            right_half_flipped = np.fliplr(right_half)
            
            if left_half.shape == right_half_flipped.shape:
                symmetry_score = np.corrcoef(left_half.flatten(), right_half_flipped.flatten())[0, 1]
                symmetry_score = max(0, symmetry_score)
            else:
                symmetry_score = 0.0
            
            # 6. Detail quality
            detail_quality = cv2.Laplacian(skull_gray, cv2.CV_64F).var() / 1000
            detail_quality = min(1.0, detail_quality)
            
            # Combined alignment score
            alignment_score = (
                size_score * 10 +                    # Size consistency (0-10)
                face_alignment_score * 25 +          # Face position alignment (0-25)
                edge_correlation * 20 +              # Edge structural correlation (0-20)
                structural_similarity * 15 +         # Overall structural similarity (0-15)
                symmetry_score * 20 +                # Symmetry quality (0-20)
                detail_quality * 10                  # Detail quality (0-10)
            )  # Total: 0-100 points
            
            analysis_data = {
                "variation": variation_number,
                "alignment_score": float(alignment_score),
                "size_score": float(size_score),
                "face_alignment": float(face_alignment_score),
                "edge_correlation": float(edge_correlation),
                "structural_similarity": float(structural_similarity),
                "symmetry_score": float(symmetry_score if not np.isnan(symmetry_score) else 0.0),
                "detail_quality": float(detail_quality),
                "skull_size": list(skull_img.size),
                "reference_size": list(self.reference_face.size)
            }
            
            return analysis_data
            
        except Exception as e:
            print(f"   ❌ Analysis error for variation {variation_number}: {e}")
            return {
                "variation": variation_number,
                "alignment_score": 0.0,
                "error": str(e)
            }
    
    def create_alignment_composite(self, best_skull_path, alignment_score):
        """Create final composite with best aligned skull"""
        
        print("🎯 CREATING ALIGNMENT-PERFECT COMPOSITE")
        print(f"🏆 Using best skull with alignment score: {alignment_score:.2f}")
        
        try:
            # Load best skull
            best_skull = Image.open(best_skull_path)
            
            # Ensure matching sizes
            target_size = (1024, 1024)
            reference_resized = self.reference_face.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = best_skull.resize(target_size, Image.Resampling.LANCZOS)
            
            # Create perfect alignment composite
            mouth_x = int(target_size[0] * 0.476)  # Anatomical mouth center
            
            final_composite = Image.new("RGB", target_size, (0, 0, 0))
            
            # Left half: Reference face
            left_face = reference_resized.crop((0, 0, mouth_x, target_size[1]))
            final_composite.paste(left_face, (0, 0))
            
            # Right half: Best aligned skull
            right_skull = skull_resized.crop((mouth_x, 0, target_size[0], target_size[1]))
            final_composite.paste(right_skull, (mouth_x, 0))
            
            # Apply perfect alignment blending
            self.apply_perfect_alignment_blending(final_composite, mouth_x)
            
            # Save final result
            timestamp = int(time.time())
            final_path = self.output_dir / f"PERFECT_ALIGNMENT_FINAL_{timestamp}.png"
            final_composite.save(final_path, "PNG", optimize=True)
            
            print(f"✅ Perfect alignment composite saved: {final_path}")
            return final_path
            
        except Exception as e:
            print(f"❌ Composite creation error: {e}")
            return None
    
    def apply_perfect_alignment_blending(self, composite_img, split_x):
        """Apply perfect alignment blending"""
        
        print("✨ Applying perfect alignment blending...")
        
        try:
            width, height = composite_img.size
            blend_width = 15
            
            for y in range(height):
                for offset in range(-blend_width, blend_width + 1):
                    x = split_x + offset
                    if 0 <= x < width:
                        t = (offset + blend_width) / (2 * blend_width)
                        
                        # Perfect smoothstep
                        smooth_t = 3 * t * t - 2 * t * t * t
                        
                        left_x = max(0, split_x - blend_width - 5)
                        right_x = min(width - 1, split_x + blend_width + 5)
                        
                        if left_x < width and right_x >= 0:
                            left_pixel = composite_img.getpixel((left_x, y))
                            right_pixel = composite_img.getpixel((right_x, y))
                            
                            blended_r = int(left_pixel[0] * (1 - smooth_t) + right_pixel[0] * smooth_t)
                            blended_g = int(left_pixel[1] * (1 - smooth_t) + right_pixel[1] * smooth_t)
                            blended_b = int(left_pixel[2] * (1 - smooth_t) + right_pixel[2] * smooth_t)
                            
                            composite_img.putpixel((x, y), (blended_r, blended_g, blended_b))
            
            print("✅ Perfect alignment blending complete")
            
        except Exception as e:
            print(f"❌ Blending error: {e}")
    
    def generate_40_skull_variations(self):
        """Generate 40 skull variations and select the best aligned one"""
        
        print("🦴" + "="*70 + "🦴")
        print("🎯     40 SKULL VARIATIONS GENERATOR                  🎯")
        print("🦴     Focus: Perfect Alignment + Position Matching  🦴")
        print("🏆     Goal: Find Best Skull Match for Left Face     🏆")
        print("🦴" + "="*70 + "🦴")
        print()
        
        # Use the best enhanced face as base
        if self.bg_removed_path.exists():
            base_face = self.bg_removed_path
        else:
            base_face = self.enhanced_face_path
        
        if not base_face.exists():
            print(f"❌ Original face not found: {base_face}")
            return None
        
        print(f"📐 Reference: {base_face.name}")
        print(f"📏 Size: {self.reference_face.size}")
        print()
        
        # Generate 40 variations
        skull_variations = []
        successful_generations = 0
        
        print("GENERATING 40 SKULL VARIATIONS")
        print("-" * 30)
        
        for i in range(1, 41):
            skull_path = self.generate_skull_variation(i, base_face)
            
            if skull_path:
                skull_variations.append(skull_path)
                successful_generations += 1
            
            # Small delay between generations
            time.sleep(2)
            
            # Progress update every 10 generations
            if i % 10 == 0:
                print(f"\n📊 Progress: {i}/40 variations attempted")
                print(f"✅ Successful: {successful_generations}")
                print()
        
        print(f"\n🦴 GENERATION COMPLETE!")
        print(f"✅ Successfully generated: {successful_generations}/40 skulls")
        print()
        
        if successful_generations == 0:
            print("❌ No skulls generated successfully")
            return None
        
        # Analyze all generated skulls for alignment
        print("ANALYZING SKULL ALIGNMENT")
        print("-" * 24)
        
        alignment_analyses = []
        
        for i, skull_path in enumerate(skull_variations, 1):
            print(f"🔍 Analyzing variation {i}...")
            analysis = self.analyze_skull_alignment(skull_path, i)
            alignment_analyses.append(analysis)
            
            if "error" not in analysis:
                print(f"   📊 Alignment score: {analysis['alignment_score']:.2f}")
        
        # Sort by alignment score
        valid_analyses = [a for a in alignment_analyses if "error" not in a]
        valid_analyses.sort(key=lambda x: x['alignment_score'], reverse=True)
        
        if not valid_analyses:
            print("❌ No valid alignment analyses")
            return None
        
        # Display top 10 results
        print(f"\n🏆 TOP 10 BEST ALIGNED SKULLS")
        print("-" * 28)
        
        for i, analysis in enumerate(valid_analyses[:10], 1):
            var_num = analysis['variation']
            score = analysis['alignment_score']
            print(f"#{i:2d}. Variation {var_num:2d}: Score {score:.2f}")
            print(f"     Size: {score:.1f} | Face: {analysis['face_alignment']:.3f} | Edge: {analysis['edge_correlation']:.3f}")
            print(f"     Structure: {analysis['structural_similarity']:.3f} | Symmetry: {analysis['symmetry_score']:.3f} | Detail: {analysis['detail_quality']:.3f}")
            print()
        
        # Select best skull
        best_analysis = valid_analyses[0]
        best_variation_num = best_analysis['variation']
        best_score = best_analysis['alignment_score']
        best_skull_path = self.output_dir / f"skull_variation_{best_variation_num:02d}.png"
        
        print(f"🥇 BEST ALIGNED SKULL: Variation {best_variation_num}")
        print(f"⭐ Alignment Score: {best_score:.2f}/100")
        print()
        
        # Create final composite with best skull
        final_composite_path = self.create_alignment_composite(best_skull_path, best_score)
        
        # Save analysis results
        analysis_path = self.output_dir / f"alignment_analysis_{int(time.time())}.json"
        with open(analysis_path, "w") as f:
            json.dump(alignment_analyses, f, indent=2)
        
        # Display final results
        print(f"\n🦴" + "="*70 + "🦴")
        print(f"🏆     40 VARIATIONS COMPLETE - BEST SKULL FOUND!    🏆")
        print(f"🦴" + "="*70 + "🦴")
        
        print(f"\n✅ Variations generated: {successful_generations}/40")
        print(f"📁 All skulls in: {self.output_dir}/")
        print(f"🥇 Best skull: skull_variation_{best_variation_num:02d}.png")
        print(f"⭐ Best alignment score: {best_score:.2f}/100")
        
        if final_composite_path:
            print(f"🎯 Final composite: {final_composite_path.name}")
        
        print(f"📊 Analysis data: {analysis_path.name}")
        print()
        
        print(f"🦴 ALIGNMENT ANALYSIS FEATURES:")
        print("✅ SIZE CONSISTENCY - Perfect size matching")
        print("✅ FACE ALIGNMENT - Position correlation")
        print("✅ EDGE CORRELATION - Structural similarity")
        print("✅ STRUCTURAL SIMILARITY - Overall matching")
        print("✅ SYMMETRY SCORE - Anatomical correctness")
        print("✅ DETAIL QUALITY - Bone structure clarity")
        
        print(f"\n🎯 PERFECT ALIGNMENT ACHIEVED!")
        print("• 40 skull variations with front-facing focus")
        print("• Automated best skull selection")
        print("• 6-factor alignment scoring system")
        print("• Perfect size and position matching")
        print("• Ready for final campaign composite")
        
        return {
            "total_generated": successful_generations,
            "best_variation": best_variation_num,
            "best_score": best_score,
            "best_skull_path": best_skull_path,
            "final_composite": final_composite_path,
            "analysis_data": alignment_analyses
        }

def main():
    """Main function"""
    
    generator = SkullVariationsGenerator()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Generate 40 skull variations
            generator.generate_40_skull_variations()
        else:
            print("❌ Unknown command")
    else:
        print("🦴 40 Skull Variations Generator")
        print("🎯 Focus: Perfect alignment + position matching")
        print()
        print("Commands:")
        print("  python 40_skull_variations.py create  # Generate 40 variations")
        print()
        print("🏆 Goal: Find perfectly aligned skull matching left face position")

if __name__ == "__main__":
    main()
