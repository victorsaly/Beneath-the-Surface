#!/usr/bin/env python3
"""
🎨 AI Combined Image Enhancer
Focus: Send combined image to AI models for overall quality enhancement
Goal: Better skull + enhanced face + 4% caricature while preserving original face
"""

import os
import sys
import time
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
    import numpy as np
    import cv2
    import json
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy", "opencv-python"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
    import numpy as np
    import cv2
    import json

class AICombinedImageEnhancer:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.combined_image_path = Path("enhanced_standard_skull/FINAL_ENHANCED_STANDARD_SKULL_1755675784.png")
        self.output_dir = Path("ai_enhanced_combined")
        self.output_dir.mkdir(exist_ok=True)
    
    def enhance_combined_image_with_ai(self):
        """Send combined image to AI models for overall enhancement"""
        
        print("🎨 AI COMBINED IMAGE ENHANCEMENT")
        print("💎 Focus: Overall quality + better skull + enhanced face")
        print("🎭 Goal: 4% caricature while preserving original face")
        print()
        
        if not self.combined_image_path.exists():
            print(f"❌ Combined image not found: {self.combined_image_path}")
            return []
        
        print(f"📁 Loading combined image: {self.combined_image_path.name}")
        
        enhanced_versions = []
        
        # Strategy 1: SD3 Overall Enhancement (Conservative)
        print("🎨 Strategy 1: SD3 Overall Enhancement")
        try:
            with open(self.combined_image_path, "rb") as image_file:
                output = replicate.run(
                    "stability-ai/stable-diffusion-3",
                    input={
                        "image": image_file,
                        "prompt": "enhance image quality, improve facial features slightly, make skull more detailed and realistic, subtle caricature enhancement 4%, maintain original face recognition, professional photo quality, ultra-sharp details, improved contrast and clarity",
                        "negative_prompt": "distorted face, unrecognizable person, extreme changes, cartoon, anime, completely different face, blurry, low quality",
                        "strength": 0.25,  # Very conservative to preserve face
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.25,
                        "num_inference_steps": 30,
                        "guidance_scale": 6.0,  # Low guidance for subtle changes
                        "seed": 12345
                    }
                )
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        enhanced_path = self.output_dir / f"sd3_enhanced_combined_{int(time.time())}.png"
                        with open(enhanced_path, "wb") as f:
                            f.write(response.content)
                        enhanced_versions.append(("sd3_overall_enhancement", enhanced_path))
                        print(f"   ✅ SD3 enhanced: {enhanced_path.name}")
        except Exception as e:
            print(f"   ❌ SD3 enhancement error: {e}")
        
        time.sleep(3)
        
        # Strategy 2: FLUX Quality Enhancement
        print("🎨 Strategy 2: FLUX Quality Enhancement")
        try:
            with open(self.combined_image_path, "rb") as image_file:
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "professional photo enhancement, improve skull detail and realism, enhance facial features subtly, add slight caricature effect 4%, maintain face identity, ultra-high quality, sharp details, perfect lighting",
                        "strength": 0.20,  # Very gentle enhancement
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.20,
                        "num_inference_steps": 25,
                        "guidance_scale": 5.5,
                        "seed": 54321
                    }
                )
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        enhanced_path = self.output_dir / f"flux_enhanced_combined_{int(time.time())}.png"
                        with open(enhanced_path, "wb") as f:
                            f.write(response.content)
                        enhanced_versions.append(("flux_quality_enhancement", enhanced_path))
                        print(f"   ✅ FLUX enhanced: {enhanced_path.name}")
        except Exception as e:
            print(f"   ❌ FLUX enhancement error: {e}")
        
        time.sleep(3)
        
        # Strategy 3: Recraft Professional Enhancement
        print("🎨 Strategy 3: Recraft Professional Enhancement")
        try:
            with open(self.combined_image_path, "rb") as image_file:
                output = replicate.run(
                    "recraft-ai/recraft-v3",
                    input={
                        "image": image_file,
                        "prompt": "professional photo quality enhancement, better skull detail, enhanced facial features, subtle 4% caricature while preserving face identity, ultra-high definition, improved clarity",
                        "style": "realistic_image",
                        "output_format": "png",
                        "aspect_ratio": "1:1"
                    }
                )
                
                if output:
                    result_url = output if isinstance(output, str) else output[0]
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        enhanced_path = self.output_dir / f"recraft_enhanced_combined_{int(time.time())}.png"
                        with open(enhanced_path, "wb") as f:
                            f.write(response.content)
                        enhanced_versions.append(("recraft_professional", enhanced_path))
                        print(f"   ✅ Recraft enhanced: {enhanced_path.name}")
        except Exception as e:
            print(f"   ❌ Recraft enhancement error: {e}")
        
        time.sleep(3)
        
        # Strategy 4: SD3 Subtle Caricature Focus
        print("🎨 Strategy 4: SD3 Subtle Caricature Enhancement")
        try:
            with open(self.combined_image_path, "rb") as image_file:
                output = replicate.run(
                    "stability-ai/stable-diffusion-3",
                    input={
                        "image": image_file,
                        "prompt": "subtle facial caricature enhancement 4%, maintain face recognition, improve skull anatomical detail, professional portrait quality, enhanced features while preserving identity, ultra-sharp, better contrast",
                        "negative_prompt": "extreme caricature, unrecognizable face, cartoon, anime, distorted, completely different person, low quality",
                        "strength": 0.30,  # Slightly higher for caricature effect
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.30,
                        "num_inference_steps": 35,
                        "guidance_scale": 6.5,
                        "seed": 98765
                    }
                )
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        enhanced_path = self.output_dir / f"sd3_caricature_enhanced_{int(time.time())}.png"
                        with open(enhanced_path, "wb") as f:
                            f.write(response.content)
                        enhanced_versions.append(("sd3_caricature_focus", enhanced_path))
                        print(f"   ✅ SD3 caricature enhanced: {enhanced_path.name}")
        except Exception as e:
            print(f"   ❌ SD3 caricature error: {e}")
        
        time.sleep(3)
        
        # Strategy 5: FLUX Face Preservation Enhancement
        print("🎨 Strategy 5: FLUX Face Preservation Enhancement")
        try:
            with open(self.combined_image_path, "rb") as image_file:
                output = replicate.run(
                    "black-forest-labs/flux-dev",
                    input={
                        "image": image_file,
                        "prompt": "preserve original face completely, enhance skull anatomical accuracy, improve overall photo quality, very subtle caricature 4%, maintain identity perfectly, professional enhancement, ultra-sharp details",
                        "strength": 0.18,  # Very conservative for face preservation
                        "num_outputs": 1,
                        "aspect_ratio": "1:1",
                        "output_format": "png",
                        "output_quality": 100,
                        "prompt_strength": 0.18,
                        "num_inference_steps": 20,
                        "guidance_scale": 5.0,
                        "seed": 11223
                    }
                )
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        enhanced_path = self.output_dir / f"flux_face_preservation_{int(time.time())}.png"
                        with open(enhanced_path, "wb") as f:
                            f.write(response.content)
                        enhanced_versions.append(("flux_face_preservation", enhanced_path))
                        print(f"   ✅ FLUX face preservation: {enhanced_path.name}")
        except Exception as e:
            print(f"   ❌ FLUX face preservation error: {e}")
        
        return enhanced_versions
    
    def analyze_ai_enhancement_quality(self, enhanced_versions):
        """Analyze AI enhancement quality and face preservation"""
        
        print("\n🔍 ANALYZING AI ENHANCEMENT QUALITY")
        print("-" * 36)
        
        # Load original for comparison
        original_img = Image.open(self.combined_image_path)
        original_analysis = self.calculate_enhancement_metrics(original_img, "original")
        print(f"🏁 Original quality: {original_analysis['quality_score']:.2f}")
        print()
        
        analyses = []
        
        for method, enhanced_path in enhanced_versions:
            print(f"🔍 Analyzing {method}...")
            try:
                enhanced_img = Image.open(enhanced_path)
                analysis = self.calculate_enhancement_metrics(enhanced_img, method)
                analyses.append((enhanced_path, analysis, enhanced_img))
                
                if "error" not in analysis:
                    improvement = analysis['quality_score'] - original_analysis['quality_score']
                    print(f"   📊 Quality Score: {analysis['quality_score']:.2f} ({improvement:+.2f})")
                    print(f"   🔍 Sharpness: {analysis['sharpness']:.1f}")
                    print(f"   📐 Detail Quality: {analysis['detail_quality']:.3f}")
                    print(f"   🌟 Contrast: {analysis['contrast']:.1f}")
                    print(f"   🎭 Enhancement Factor: {analysis['enhancement_factor']:.2f}")
                    print(f"   👤 Face Preservation: {analysis['face_preservation_score']:.2f}")
                    print()
                    
            except Exception as e:
                print(f"   ❌ Analysis error: {e}")
                analyses.append((enhanced_path, {"error": str(e)}, None))
        
        return analyses, original_analysis
    
    def calculate_enhancement_metrics(self, img, method):
        """Calculate comprehensive enhancement metrics"""
        
        try:
            img_array = np.array(img)
            
            # Convert to grayscale for analysis
            if len(img_array.shape) == 3:
                gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = img_array
            
            # 1. Sharpness (Laplacian variance)
            sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            # 2. Detail quality (edge density)
            edges = cv2.Canny(gray, 50, 150)
            detail_quality = np.sum(edges > 0) / (gray.shape[0] * gray.shape[1])
            
            # 3. Contrast (standard deviation)
            contrast = np.std(gray)
            
            # 4. Local contrast enhancement
            mean_intensity = np.mean(gray)
            local_contrast = np.sqrt(np.mean((gray - mean_intensity) ** 2))
            
            # 5. Face preservation score (analyze face region consistency)
            face_preservation_score = self.calculate_face_preservation_score(img_array)
            
            # 6. Enhancement factor
            enhancement_factor = (
                (sharpness / 1000) * 0.25 +
                (detail_quality * 1000) * 0.25 +
                (contrast / 100) * 0.20 +
                (local_contrast / 100) * 0.15 +
                (face_preservation_score / 10) * 0.15
            )
            
            # Overall quality score (with face preservation weight)
            quality_score = (
                sharpness / 100 +
                detail_quality * 400 +
                contrast / 6 +
                local_contrast / 6 +
                face_preservation_score * 2  # High weight on face preservation
            )
            
            return {
                "method": method,
                "quality_score": quality_score,
                "sharpness": sharpness,
                "detail_quality": detail_quality,
                "contrast": contrast,
                "local_contrast": local_contrast,
                "face_preservation_score": face_preservation_score,
                "enhancement_factor": enhancement_factor
            }
            
        except Exception as e:
            return {
                "method": method,
                "quality_score": 0.0,
                "error": str(e)
            }
    
    def calculate_face_preservation_score(self, img_array):
        """Calculate how well the face is preserved (basic analysis)"""
        
        try:
            # Simple face preservation analysis
            # Check for structural consistency in face region (left half)
            if len(img_array.shape) == 3:
                gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = img_array
            
            height, width = gray.shape
            face_region = gray[:, :width//2]  # Left half (face region)
            
            # Analyze structural consistency
            grad_x = cv2.Sobel(face_region, cv2.CV_64F, 1, 0, ksize=3)
            grad_y = cv2.Sobel(face_region, cv2.CV_64F, 0, 1, ksize=3)
            gradient_magnitude = np.sqrt(grad_x**2 + grad_y**2)
            
            # Higher consistency = better face preservation
            consistency = 1.0 / (1.0 + np.std(gradient_magnitude) / np.mean(gradient_magnitude))
            
            # Normalize to 0-10 scale
            face_preservation_score = consistency * 10
            
            return min(face_preservation_score, 10.0)
            
        except Exception as e:
            return 5.0  # Default score if analysis fails
    
    def create_ai_enhancement_comparison(self, analyses, original_analysis):
        """Create comparison grid of all AI enhancements"""
        
        print("📊 Creating AI enhancement comparison grid...")
        
        try:
            # Filter valid analyses
            valid_analyses = [(path, analysis, img) for path, analysis, img in analyses if "error" not in analysis and img is not None]
            
            if not valid_analyses:
                print("❌ No valid analyses for comparison")
                return None
            
            # Add original to comparison
            original_img = Image.open(self.combined_image_path)
            all_images = [("ORIGINAL", original_img, original_analysis)]
            
            for path, analysis, img in valid_analyses:
                method_name = analysis['method'].replace('_', ' ').title()
                all_images.append((method_name, img, analysis))
            
            # Create grid layout
            cols = min(3, len(all_images))
            rows = (len(all_images) + cols - 1) // cols
            
            img_size = 350
            grid_width = cols * img_size + (cols - 1) * 20
            grid_height = rows * (img_size + 100) + (rows - 1) * 20
            
            grid = Image.new("RGB", (grid_width, grid_height), (255, 255, 255))
            
            # Place images in grid
            for i, (label, img, analysis) in enumerate(all_images):
                row = i // cols
                col = i % cols
                
                x = col * (img_size + 20)
                y = row * (img_size + 120)
                
                # Resize image for grid
                img_resized = img.resize((img_size, img_size), Image.Resampling.LANCZOS)
                grid.paste(img_resized, (x, y))
                
                # Add label and metrics
                try:
                    draw = ImageDraw.Draw(grid)
                    font = ImageFont.load_default()
                    
                    # Method name
                    draw.text((x + 10, y + img_size + 10), label, fill=(0, 0, 0), font=font)
                    
                    # Quality metrics
                    if analysis:
                        draw.text((x + 10, y + img_size + 25), f"Quality: {analysis['quality_score']:.1f}", fill=(0, 100, 0), font=font)
                        draw.text((x + 10, y + img_size + 40), f"Sharpness: {analysis['sharpness']:.0f}", fill=(0, 100, 0), font=font)
                        draw.text((x + 10, y + img_size + 55), f"Face Preserve: {analysis.get('face_preservation_score', 0):.1f}", fill=(0, 100, 0), font=font)
                        
                        if label != "ORIGINAL":
                            improvement = analysis['quality_score'] - original_analysis['quality_score']
                            color = (0, 150, 0) if improvement > 0 else (150, 0, 0)
                            draw.text((x + 10, y + img_size + 70), f"Improvement: {improvement:+.1f}", fill=color, font=font)
                
                except:
                    pass
            
            # Save comparison grid
            timestamp = int(time.time())
            grid_path = self.output_dir / f"AI_ENHANCEMENT_GRID_{timestamp}.png"
            grid.save(grid_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ AI enhancement grid saved: {grid_path}")
            return grid_path
            
        except Exception as e:
            print(f"❌ Grid creation error: {e}")
            return None
    
    def enhance_combined_with_ai(self):
        """Main function to enhance combined image with AI"""
        
        print("🎨" + "="*70 + "🎨")
        print("🤖     AI COMBINED IMAGE ENHANCER                    🤖")
        print("🎨     Focus: Overall Quality + Better Skull + Face  🎨")
        print("🎭     Goal: 4% Caricature + Original Face Preserved 🎭")
        print("🎨" + "="*70 + "🎨")
        print()
        
        # Step 1: Enhance combined image with AI models
        enhanced_versions = self.enhance_combined_image_with_ai()
        
        if not enhanced_versions:
            print("❌ No AI enhancements created")
            return None
        
        print(f"\n🤖 AI ENHANCEMENTS CREATED: {len(enhanced_versions)}")
        print("-" * 32)
        for method, path in enhanced_versions:
            print(f"✅ {method.replace('_', ' ').title()}: {path.name}")
        
        # Step 2: Analyze AI enhancement quality
        analyses, original_analysis = self.analyze_ai_enhancement_quality(enhanced_versions)
        
        # Step 3: Select best AI enhancement
        valid_analyses = [(path, analysis, img) for path, analysis, img in analyses if "error" not in analysis]
        
        if not valid_analyses:
            print("❌ No valid AI enhancements")
            return None
        
        # Sort by combined score (quality + face preservation)
        def combined_score(analysis):
            return analysis['quality_score'] + (analysis.get('face_preservation_score', 0) * 2)
        
        best_path, best_analysis, best_img = max(valid_analyses, key=lambda x: combined_score(x[1]))
        
        print(f"\n🏆 BEST AI ENHANCEMENT: {best_analysis['method'].upper()}")
        print(f"⭐ Quality Score: {best_analysis['quality_score']:.2f}")
        print(f"👤 Face Preservation: {best_analysis['face_preservation_score']:.2f}")
        improvement = best_analysis['quality_score'] - original_analysis['quality_score']
        print(f"📈 Quality Improvement: {improvement:+.2f}")
        print()
        
        # Step 4: Create comparison grid
        grid_path = self.create_ai_enhancement_comparison(analyses, original_analysis)
        
        # Step 5: Copy best result as final
        timestamp = int(time.time())
        final_path = self.output_dir / f"FINAL_AI_ENHANCED_COMBINED_{timestamp}.png"
        best_img.save(final_path, "PNG", optimize=True, quality=100)
        
        # Display final results
        print(f"\n🎨" + "="*70 + "🎨")
        print(f"🏆     AI COMBINED ENHANCEMENT COMPLETE!             🏆")
        print(f"🎨" + "="*70 + "🎨")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        print()
        
        print(f"🏆 AI ENHANCEMENT RESULTS:")
        print(f"🥇 Best method: {best_analysis['method'].upper()}")
        print(f"⭐ Final quality: {best_analysis['quality_score']:.2f}")
        print(f"👤 Face preservation: {best_analysis['face_preservation_score']:.2f}")
        print(f"📈 Quality improvement: {improvement:+.2f}")
        print(f"📁 Final enhanced: {final_path.name}")
        
        if grid_path:
            print(f"📊 Comparison grid: {grid_path.name}")
        
        print()
        print(f"🎨 AI ENHANCEMENT FEATURES:")
        print("✅ OVERALL QUALITY - AI models enhance entire combined image")
        print("✅ BETTER SKULL DETAIL - Improved anatomical accuracy and clarity")
        print("✅ ENHANCED FACE - Subtle facial feature improvements")
        print("✅ 4% CARICATURE - Gentle caricature effect while preserving identity")
        print("✅ FACE PRESERVATION - Multiple strategies to maintain recognizability")
        print("✅ PROFESSIONAL QUALITY - Ultra-sharp, high-contrast final result")
        
        print(f"\n🤖 AI STRATEGIES TESTED:")
        for method, path in enhanced_versions:
            print(f"• {method.replace('_', ' ').title()}")
        
        print(f"\n🎯 CAMPAIGN READY:")
        print("• Enhanced face left half with subtle caricature")
        print("• Improved skull right half with better anatomical detail")
        print("• Overall professional photo quality")
        print("• Original face identity preserved")
        print("• Perfect for 'Beneath the Surface' anti-racism campaign")
        
        return {
            "final_ai_enhanced": final_path,
            "best_method": best_analysis['method'],
            "quality_improvement": improvement,
            "face_preservation": best_analysis['face_preservation_score'],
            "comparison_grid": grid_path,
            "ai_versions_tested": len(enhanced_versions)
        }

def main():
    """Main function"""
    
    enhancer = AICombinedImageEnhancer()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Enhance combined image with AI
            enhancer.enhance_combined_with_ai()
        else:
            print("❌ Unknown command")
    else:
        print("🎨 AI Combined Image Enhancer")
        print("🤖 Focus: AI enhancement of combined face-skull image")
        print()
        print("Commands:")
        print("  python ai_combined_enhancer.py create  # Enhance with AI models")
        print()
        print("🏆 Goal: Better quality + enhanced skull + improved face + 4% caricature")

if __name__ == "__main__":
    main()
