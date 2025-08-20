#!/usr/bin/env python3
"""
⚡ Skull Quality Enhancer
Focus: Take standard skull and enhance image quality without distortion
Goal: Improve visual quality, sharpness, contrast while preserving natural look
"""

import os
import sys
import time
from pathlib import Path
try:
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    from scipy import ndimage
    from scipy.ndimage import gaussian_filter
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "pillow", "numpy", "opencv-python", "scipy"])
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageOps
    import numpy as np
    import cv2
    from scipy import ndimage
    from scipy.ndimage import gaussian_filter

class SkullQualityEnhancer:
    def __init__(self):
        self.enhanced_face_path = Path("../outputs/quality_tests/3_image_tests/IMAGE_1_ENHANCED_FACE_1755674511.png")
        self.standard_skull_path = Path("../outputs/quality_tests/3_image_tests/IMAGE_2_PURE_SKULL_enhanced_variation01_1755674547.png")
        self.output_dir = Path("enhanced_standard_skull")
        self.output_dir.mkdir(exist_ok=True)
    
    def apply_multiple_enhancement_techniques(self, skull_img):
        """Apply multiple enhancement techniques to improve skull quality"""
        
        print("⚡ Applying multiple enhancement techniques...")
        
        enhanced_skulls = []
        
        # Enhancement 1: Advanced Sharpening
        print("🔍 Enhancement 1: Advanced Sharpening")
        try:
            skull_sharp = skull_img.copy()
            
            # Multi-stage sharpening
            enhancer = ImageEnhance.Sharpness(skull_sharp)
            skull_sharp = enhancer.enhance(1.3)
            
            # Unsharp mask with multiple passes
            skull_sharp = skull_sharp.filter(ImageFilter.UnsharpMask(radius=1.5, percent=150, threshold=2))
            skull_sharp = skull_sharp.filter(ImageFilter.UnsharpMask(radius=0.8, percent=100, threshold=1))
            
            # Final edge enhancement
            skull_sharp = skull_sharp.filter(ImageFilter.EDGE_ENHANCE_MORE)
            
            timestamp = int(time.time())
            sharp_path = self.output_dir / f"enhanced_advanced_sharpening_{timestamp}.png"
            skull_sharp.save(sharp_path, "PNG", optimize=True, quality=100)
            enhanced_skulls.append(("advanced_sharpening", sharp_path, skull_sharp))
            print(f"   ✅ Advanced sharpening: {sharp_path.name}")
            
        except Exception as e:
            print(f"   ❌ Advanced sharpening error: {e}")
        
        time.sleep(1)
        
        # Enhancement 2: Contrast & Brightness Optimization
        print("🌟 Enhancement 2: Contrast & Brightness Optimization")
        try:
            skull_contrast = skull_img.copy()
            
            # Contrast enhancement
            enhancer = ImageEnhance.Contrast(skull_contrast)
            skull_contrast = enhancer.enhance(1.25)
            
            # Brightness adjustment
            enhancer = ImageEnhance.Brightness(skull_contrast)
            skull_contrast = enhancer.enhance(1.05)
            
            # Color enhancement (even for grayscale-looking skulls)
            enhancer = ImageEnhance.Color(skull_contrast)
            skull_contrast = enhancer.enhance(1.1)
            
            timestamp = int(time.time())
            contrast_path = self.output_dir / f"enhanced_contrast_brightness_{timestamp}.png"
            skull_contrast.save(contrast_path, "PNG", optimize=True, quality=100)
            enhanced_skulls.append(("contrast_brightness", contrast_path, skull_contrast))
            print(f"   ✅ Contrast & brightness: {contrast_path.name}")
            
        except Exception as e:
            print(f"   ❌ Contrast enhancement error: {e}")
        
        time.sleep(1)
        
        # Enhancement 3: Detail Enhancement (Histogram Equalization)
        print("📊 Enhancement 3: Detail Enhancement")
        try:
            skull_detail = skull_img.copy()
            
            # Convert to numpy for advanced processing
            skull_array = np.array(skull_detail)
            
            # Apply CLAHE (Contrast Limited Adaptive Histogram Equalization) to each channel
            clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
            
            if len(skull_array.shape) == 3:
                # RGB image
                skull_lab = cv2.cvtColor(skull_array, cv2.COLOR_RGB2LAB)
                skull_lab[:,:,0] = clahe.apply(skull_lab[:,:,0])
                skull_enhanced = cv2.cvtColor(skull_lab, cv2.COLOR_LAB2RGB)
            else:
                # Grayscale
                skull_enhanced = clahe.apply(skull_array)
            
            skull_detail = Image.fromarray(skull_enhanced)
            
            # Additional sharpening after detail enhancement
            skull_detail = skull_detail.filter(ImageFilter.SHARPEN)
            
            timestamp = int(time.time())
            detail_path = self.output_dir / f"enhanced_detail_clahe_{timestamp}.png"
            skull_detail.save(detail_path, "PNG", optimize=True, quality=100)
            enhanced_skulls.append(("detail_enhancement", detail_path, skull_detail))
            print(f"   ✅ Detail enhancement: {detail_path.name}")
            
        except Exception as e:
            print(f"   ❌ Detail enhancement error: {e}")
        
        time.sleep(1)
        
        # Enhancement 4: Edge Definition Enhancement
        print("📐 Enhancement 4: Edge Definition Enhancement")
        try:
            skull_edges = skull_img.copy()
            skull_array = np.array(skull_edges)
            
            # Convert to grayscale for edge detection
            if len(skull_array.shape) == 3:
                gray = cv2.cvtColor(skull_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = skull_array
            
            # Detect edges
            edges = cv2.Canny(gray, 50, 150)
            
            # Create edge mask
            edge_mask = edges / 255.0
            
            # Enhance edges in original image
            enhanced_array = skull_array.copy().astype(np.float32)
            
            if len(skull_array.shape) == 3:
                for c in range(3):
                    enhanced_array[:,:,c] = enhanced_array[:,:,c] + (edge_mask * 30)  # Boost edge areas
            else:
                enhanced_array = enhanced_array + (edge_mask * 30)
            
            enhanced_array = np.clip(enhanced_array, 0, 255)
            skull_edges = Image.fromarray(enhanced_array.astype(np.uint8))
            
            # Final smoothing to avoid harsh edges
            skull_edges = skull_edges.filter(ImageFilter.GaussianBlur(radius=0.5))
            
            timestamp = int(time.time())
            edges_path = self.output_dir / f"enhanced_edge_definition_{timestamp}.png"
            skull_edges.save(edges_path, "PNG", optimize=True, quality=100)
            enhanced_skulls.append(("edge_definition", edges_path, skull_edges))
            print(f"   ✅ Edge definition: {edges_path.name}")
            
        except Exception as e:
            print(f"   ❌ Edge enhancement error: {e}")
        
        time.sleep(1)
        
        # Enhancement 5: Composite Best Features
        print("🎨 Enhancement 5: Composite Best Features")
        try:
            if len(enhanced_skulls) >= 2:
                # Take best features from multiple enhancements
                base_skull = enhanced_skulls[0][2]  # Start with first enhancement
                
                for i in range(1, min(3, len(enhanced_skulls))):  # Combine up to 3 enhancements
                    other_skull = enhanced_skulls[i][2]
                    
                    # Weighted blend (favor the base)
                    base_array = np.array(base_skull).astype(np.float32)
                    other_array = np.array(other_skull).astype(np.float32)
                    
                    # 70% base, 30% other enhancement
                    composite_array = (base_array * 0.7 + other_array * 0.3)
                    base_skull = Image.fromarray(composite_array.astype(np.uint8))
                
                # Final polish
                enhancer = ImageEnhance.Sharpness(base_skull)
                composite_skull = enhancer.enhance(1.1)
                
                timestamp = int(time.time())
                composite_path = self.output_dir / f"enhanced_composite_{timestamp}.png"
                composite_skull.save(composite_path, "PNG", optimize=True, quality=100)
                enhanced_skulls.append(("composite_best", composite_path, composite_skull))
                print(f"   ✅ Composite best features: {composite_path.name}")
            
        except Exception as e:
            print(f"   ❌ Composite enhancement error: {e}")
        
        return enhanced_skulls
    
    def analyze_enhancement_quality(self, enhanced_skulls, original_skull):
        """Analyze and compare enhancement quality"""
        
        print("📊 ANALYZING ENHANCEMENT QUALITY")
        print("-" * 33)
        
        # Analyze original skull first
        original_analysis = self.calculate_image_quality_metrics(original_skull, "original")
        print(f"🏁 Original skull quality: {original_analysis['quality_score']:.2f}")
        print()
        
        analyses = []
        
        for method, path, skull_img in enhanced_skulls:
            print(f"🔍 Analyzing {method}...")
            analysis = self.calculate_image_quality_metrics(skull_img, method)
            analyses.append((path, analysis, skull_img))
            
            if "error" not in analysis:
                improvement = analysis['quality_score'] - original_analysis['quality_score']
                print(f"   📊 Quality Score: {analysis['quality_score']:.2f} ({improvement:+.2f})")
                print(f"   🔍 Sharpness: {analysis['sharpness']:.1f}")
                print(f"   📐 Edge Quality: {analysis['edge_quality']:.3f}")
                print(f"   🌟 Contrast: {analysis['contrast']:.1f}")
                print(f"   ⚡ Enhancement Factor: {analysis['enhancement_factor']:.2f}")
                print()
        
        return analyses, original_analysis
    
    def calculate_image_quality_metrics(self, img, method):
        """Calculate comprehensive image quality metrics"""
        
        try:
            img_array = np.array(img)
            
            # Convert to grayscale for analysis
            if len(img_array.shape) == 3:
                gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
            else:
                gray = img_array
            
            # 1. Sharpness (Laplacian variance)
            sharpness = cv2.Laplacian(gray, cv2.CV_64F).var()
            
            # 2. Edge quality (Canny edge density)
            edges = cv2.Canny(gray, 50, 150)
            edge_quality = np.sum(edges > 0) / (gray.shape[0] * gray.shape[1])
            
            # 3. Contrast (standard deviation)
            contrast = np.std(gray)
            
            # 4. Local contrast (RMS contrast)
            mean_intensity = np.mean(gray)
            rms_contrast = np.sqrt(np.mean((gray - mean_intensity) ** 2))
            
            # 5. Detail richness (gradient magnitude)
            grad_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
            grad_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)
            detail_richness = np.mean(np.sqrt(grad_x**2 + grad_y**2))
            
            # 6. Enhancement factor (combination of improvements)
            enhancement_factor = (
                (sharpness / 1000) * 0.3 +
                (edge_quality * 1000) * 0.3 +
                (contrast / 100) * 0.2 +
                (rms_contrast / 100) * 0.2
            )
            
            # Overall quality score
            quality_score = (
                sharpness / 100 +
                edge_quality * 500 +
                contrast / 5 +
                rms_contrast / 5 +
                detail_richness / 20
            )
            
            return {
                "method": method,
                "quality_score": quality_score,
                "sharpness": sharpness,
                "edge_quality": edge_quality,
                "contrast": contrast,
                "rms_contrast": rms_contrast,
                "detail_richness": detail_richness,
                "enhancement_factor": enhancement_factor
            }
            
        except Exception as e:
            return {
                "method": method,
                "quality_score": 0.0,
                "error": str(e)
            }
    
    def create_enhanced_clean_center_split(self, best_enhanced_skull):
        """Create final image with enhanced skull + clean center split"""
        
        print("✂️ CREATING ENHANCED CLEAN CENTER SPLIT")
        print(f"🏆 Using best enhanced skull")
        print()
        
        try:
            # Load enhanced face
            if not self.enhanced_face_path.exists():
                print("❌ Enhanced face not found")
                return None
            
            enhanced_face = Image.open(self.enhanced_face_path)
            
            # Ensure same size
            target_size = (1024, 1024)
            face_resized = enhanced_face.resize(target_size, Image.Resampling.LANCZOS)
            skull_resized = best_enhanced_skull.resize(target_size, Image.Resampling.LANCZOS)
            
            # Clean center split at x = 512
            center_x = target_size[0] // 2
            
            print(f"✂️ Clean center split at x = {center_x}")
            
            # Create final image
            final_image = Image.new("RGB", target_size)
            
            # Left half: Enhanced face
            left_face = face_resized.crop((0, 0, center_x, target_size[1]))
            final_image.paste(left_face, (0, 0))
            
            # Right half: Enhanced skull
            right_skull = skull_resized.crop((center_x, 0, target_size[0], target_size[1]))
            final_image.paste(right_skull, (center_x, 0))
            
            # Apply final minimal enhancement to entire image
            enhancer = ImageEnhance.Contrast(final_image)
            final_image = enhancer.enhance(1.02)
            
            # Save final result
            timestamp = int(time.time())
            final_path = self.output_dir / f"FINAL_ENHANCED_STANDARD_SKULL_{timestamp}.png"
            final_image.save(final_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Enhanced final image saved: {final_path}")
            print(f"📏 Size: {final_image.size}")
            print(f"✂️ Split: Clean center (x={center_x})")
            print()
            
            return final_path, final_image
            
        except Exception as e:
            print(f"❌ Final image creation error: {e}")
            return None, None
    
    def create_enhancement_comparison(self, final_path, analyses, original_analysis):
        """Create comparison showing all enhancements"""
        
        print("📊 Creating enhancement comparison...")
        
        try:
            # Create grid showing original vs enhancements
            final_img = Image.open(final_path)
            
            # Load original for comparison
            original_skull = Image.open(self.standard_skull_path)
            
            # Create before/after comparison
            comp_width = 512
            comp_height = 512
            
            # Resize for comparison
            original_resized = original_skull.resize((comp_width, comp_height), Image.Resampling.LANCZOS)
            final_resized = final_img.resize((comp_width, comp_height), Image.Resampling.LANCZOS)
            
            # Create comparison canvas
            comparison = Image.new("RGB", (comp_width * 2 + 30, comp_height + 100), (255, 255, 255))
            
            # Paste images
            comparison.paste(original_resized, (10, 40))
            comparison.paste(final_resized, (comp_width + 30, 40))
            
            # Add labels and metrics
            try:
                draw = ImageDraw.Draw(comparison)
                font = ImageFont.load_default()
                
                draw.text((comp_width//2 - 50, 10), "STANDARD SKULL", fill=(0, 0, 0), font=font)
                draw.text((comp_width + comp_width//2 - 60, 10), "ENHANCED STANDARD SKULL", fill=(0, 0, 0), font=font)
                
                # Add quality metrics
                draw.text((10, comp_height + 50), f"Quality: {original_analysis['quality_score']:.1f}", fill=(100, 100, 100), font=font)
                draw.text((10, comp_height + 65), f"Sharpness: {original_analysis['sharpness']:.0f}", fill=(100, 100, 100), font=font)
                draw.text((10, comp_height + 80), f"Contrast: {original_analysis['contrast']:.0f}", fill=(100, 100, 100), font=font)
                
                if analyses:
                    best_analysis = max(analyses, key=lambda x: x[1]['quality_score'])[1]
                    improvement = best_analysis['quality_score'] - original_analysis['quality_score']
                    
                    draw.text((comp_width + 30, comp_height + 50), f"Quality: {best_analysis['quality_score']:.1f} (+{improvement:.1f})", fill=(0, 150, 0), font=font)
                    draw.text((comp_width + 30, comp_height + 65), f"Sharpness: {best_analysis['sharpness']:.0f}", fill=(0, 150, 0), font=font)
                    draw.text((comp_width + 30, comp_height + 80), f"Contrast: {best_analysis['contrast']:.0f}", fill=(0, 150, 0), font=font)
                
            except:
                pass
            
            # Save comparison
            timestamp = int(time.time())
            comp_path = self.output_dir / f"ENHANCEMENT_COMPARISON_{timestamp}.png"
            comparison.save(comp_path, "PNG", optimize=True, quality=100)
            
            print(f"✅ Enhancement comparison saved: {comp_path}")
            return comp_path
            
        except Exception as e:
            print(f"❌ Comparison creation error: {e}")
            return None
    
    def enhance_standard_skull_quality(self):
        """Main function to enhance standard skull quality"""
        
        print("⚡" + "="*70 + "⚡")
        print("🔧     SKULL QUALITY ENHANCER                        🔧")
        print("⚡     Focus: Enhance Standard Skull Image Quality   ⚡")
        print("🏆     Goal: Better Quality Without Distortion       🏆")
        print("⚡" + "="*70 + "⚡")
        print()
        
        # Load standard skull
        if not self.standard_skull_path.exists():
            print(f"❌ Standard skull not found: {self.standard_skull_path}")
            return None
        
        print(f"📁 Loading standard skull: {self.standard_skull_path.name}")
        original_skull = Image.open(self.standard_skull_path)
        print(f"📏 Original size: {original_skull.size}")
        print()
        
        # Apply multiple enhancement techniques
        enhanced_skulls = self.apply_multiple_enhancement_techniques(original_skull)
        
        if not enhanced_skulls:
            print("❌ No enhancements created")
            return None
        
        # Analyze enhancement quality
        analyses, original_analysis = self.analyze_enhancement_quality(enhanced_skulls, original_skull)
        
        # Select best enhancement
        if not analyses:
            print("❌ No valid analyses")
            return None
        
        best_path, best_analysis, best_skull = max(analyses, key=lambda x: x[1]['quality_score'])
        
        print(f"🏆 BEST ENHANCEMENT: {best_analysis['method'].upper()}")
        print(f"⭐ Quality Score: {best_analysis['quality_score']:.2f}")
        improvement = best_analysis['quality_score'] - original_analysis['quality_score']
        print(f"📈 Improvement: +{improvement:.2f} ({(improvement/original_analysis['quality_score']*100):+.1f}%)")
        print()
        
        # Create enhanced clean center split
        final_path, final_image = self.create_enhanced_clean_center_split(best_skull)
        
        if not final_path:
            print("❌ Failed to create final enhanced image")
            return None
        
        # Create enhancement comparison
        comp_path = self.create_enhancement_comparison(final_path, analyses, original_analysis)
        
        # Display final results
        print(f"\n⚡" + "="*70 + "⚡")
        print(f"🏆     SKULL QUALITY ENHANCEMENT COMPLETE!           🏆")
        print(f"⚡" + "="*70 + "⚡")
        
        print(f"\n📁 All files in: {self.output_dir}/")
        print()
        
        print(f"🏆 ENHANCEMENT RESULTS:")
        print(f"🥇 Best method: {best_analysis['method'].upper()}")
        print(f"⭐ Final quality: {best_analysis['quality_score']:.2f}")
        print(f"📈 Improvement: +{improvement:.2f} ({(improvement/original_analysis['quality_score']*100):+.1f}%)")
        print(f"📁 Enhanced final: {final_path.name}")
        
        if comp_path:
            print(f"📊 Comparison: {comp_path.name}")
        
        print()
        print(f"⚡ ENHANCEMENT TECHNIQUES APPLIED:")
        print("✅ ADVANCED SHARPENING - Multi-stage UnsharpMask + edge enhancement")
        print("✅ CONTRAST OPTIMIZATION - Contrast, brightness, color enhancement")
        print("✅ DETAIL ENHANCEMENT - CLAHE histogram equalization")
        print("✅ EDGE DEFINITION - Canny edge detection + selective enhancement")
        print("✅ COMPOSITE FEATURES - Best aspects from multiple enhancements")
        print("✅ CLEAN CENTER SPLIT - x=512 split with enhanced skull")
        
        print(f"\n🔍 QUALITY IMPROVEMENTS:")
        print(f"• Sharpness: {original_analysis['sharpness']:.0f} → {best_analysis['sharpness']:.0f}")
        print(f"• Edge Quality: {original_analysis['edge_quality']:.3f} → {best_analysis['edge_quality']:.3f}")
        print(f"• Contrast: {original_analysis['contrast']:.0f} → {best_analysis['contrast']:.0f}")
        print(f"• Enhancement Factor: {best_analysis['enhancement_factor']:.2f}")
        
        return {
            "enhanced_final": final_path,
            "best_method": best_analysis['method'],
            "quality_improvement": improvement,
            "improvement_percentage": (improvement/original_analysis['quality_score']*100),
            "comparison": comp_path,
            "enhancements_tested": len(enhanced_skulls)
        }

def main():
    """Main function"""
    
    enhancer = SkullQualityEnhancer()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Enhance standard skull quality
            enhancer.enhance_standard_skull_quality()
        else:
            print("❌ Unknown command")
    else:
        print("⚡ Skull Quality Enhancer")
        print("🔧 Focus: Enhance standard skull image quality")
        print()
        print("Commands:")
        print("  python skull_quality_enhancer.py create  # Enhance standard skull")
        print()
        print("🏆 Goal: Better quality standard skull + clean center split")

if __name__ == "__main__":
    main()
