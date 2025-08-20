#!/usr/bin/env python3
"""
🔬 Advanced Model Explorer & Data Analysis
Tests multiple specialized models and approaches
Professional photo editing + medical imaging models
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

class AdvancedModelExplorer:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.enhanced_face_path = Path("remini_style_enhancement/real_esrgan_enhanced_1755640253.png")
        self.bg_removed_path = Path("background_removed_campaign/bg_removed_real_esrgan_1755640593.png")
        self.output_dir = Path("advanced_model_exploration")
        self.output_dir.mkdir(exist_ok=True)
    
    def test_flux_schnell_model(self, image_path):
        """Test FLUX Schnell for faster, better results"""
        
        print("⚡ TESTING FLUX SCHNELL MODEL")
        print("💎 Method: FLUX Schnell - faster, more stable generation")
        print("🎯 Goal: Better skull generation with improved stability")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 FLUX Schnell skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "black-forest-labs/flux-schnell",
                    input={
                        "image": image_file,
                        "prompt": "Transform this man's face to anatomical skull while maintaining exact same head position, angle, and background. The skull shows pale bone anatomy with frontal bone, orbital cavities exactly where eyes are located, nasal aperture matching nose position, maxilla and mandible jaw structure. Hair completely preserved and unchanged. Clothes completely preserved and unchanged. Background identical. The skull faces forward in exactly the same direction as the original face. Medical accuracy with realistic bone coloration. Professional medical illustration quality.",
                        "num_inference_steps": 4,  # Schnell is optimized for fewer steps
                        "num_outputs": 1
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ FLUX Schnell complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"flux_schnell_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 FLUX Schnell skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No FLUX Schnell output received")
                    return None
                    
        except Exception as e:
            print(f"❌ FLUX Schnell error: {e}")
            return None
    
    def test_photomaker_model(self, image_path):
        """Test PhotoMaker for professional photo editing"""
        
        print("📸 TESTING PHOTOMAKER MODEL")
        print("💎 Method: PhotoMaker - professional photo manipulation")
        print("🎯 Goal: Professional-grade skull transformation")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 PhotoMaker skull transformation...")
                start_time = time.time()
                
                output = replicate.run(
                    "tencentarc/photomaker",
                    input={
                        "input_image": image_file,
                        "prompt": "anatomical skull transformation, medical illustration, pale bone structure, frontal bone, orbital cavities, nasal aperture, maxilla, mandible, professional medical accuracy",
                        "negative_prompt": "unrealistic, cartoon, distorted, blurry, low quality",
                        "num_steps": 50,
                        "style_strength_ratio": 20,
                        "num_outputs": 1,
                        "guidance_scale": 5,
                        "seed": 42
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ PhotoMaker complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"photomaker_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 PhotoMaker skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No PhotoMaker output received")
                    return None
                    
        except Exception as e:
            print(f"❌ PhotoMaker error: {e}")
            return None
    
    def test_stable_diffusion_3_model(self, image_path):
        """Test Stable Diffusion 3 for advanced generation"""
        
        print("🎨 TESTING STABLE DIFFUSION 3 MODEL")
        print("💎 Method: SD3 - latest stable diffusion technology")
        print("🎯 Goal: Advanced skull generation with better control")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Stable Diffusion 3 skull generation...")
                start_time = time.time()
                
                output = replicate.run(
                    "stability-ai/stable-diffusion-3",
                    input={
                        "image": image_file,
                        "prompt": "Transform human face to anatomical skull maintaining exact pose and position. Medical illustration showing frontal bone, orbital sockets, nasal cavity, maxilla, mandible. Pale bone coloration with realistic anatomy. Preserve hair, clothes, and background exactly. Same head angle and position.",
                        "negative_prompt": "cartoon, unrealistic, distorted, different pose, changed background, hair changes, clothing changes",
                        "strength": 0.8,
                        "num_inference_steps": 28,
                        "guidance_scale": 7.0
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Stable Diffusion 3 complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"sd3_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 SD3 skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No SD3 output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Stable Diffusion 3 error: {e}")
            return None
    
    def test_ideogram_model(self, image_path):
        """Test Ideogram for creative transformations"""
        
        print("🎭 TESTING IDEOGRAM MODEL")
        print("💎 Method: Ideogram - creative AI transformations")
        print("🎯 Goal: Creative skull transformation with good alignment")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Ideogram skull transformation...")
                start_time = time.time()
                
                output = replicate.run(
                    "ideogram-ai/ideogram-v2",
                    input={
                        "image": image_file,
                        "prompt": "anatomical skull transformation maintaining exact facial structure and positioning, medical illustration, bone anatomy, realistic skull features",
                        "magic_prompt_option": "Auto",
                        "aspect_ratio": "1:1",
                        "model": "V_2",
                        "seed": 42
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Ideogram complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"ideogram_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Ideogram skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Ideogram output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Ideogram error: {e}")
            return None
    
    def test_recraft_model(self, image_path):
        """Test Recraft for professional transformations"""
        
        print("🔧 TESTING RECRAFT MODEL")
        print("💎 Method: Recraft - professional image transformation")
        print("🎯 Goal: Professional skull transformation")
        print()
        
        try:
            with open(image_path, "rb") as image_file:
                print("🚀 Recraft skull transformation...")
                start_time = time.time()
                
                output = replicate.run(
                    "recraft-ai/recraft-v3",
                    input={
                        "image": image_file,
                        "prompt": "transform to anatomical skull while maintaining exact head position and background, medical illustration style, realistic bone anatomy",
                        "style": "realistic_image",
                        "size": "1024x1024"
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Recraft complete! ({generation_time:.1f}s)")
                    
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        skull_path = self.output_dir / f"recraft_skull_{timestamp}.png"
                        
                        with open(skull_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Recraft skull saved: {skull_path}")
                        return skull_path
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No Recraft output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Recraft error: {e}")
            return None
    
    def create_comprehensive_comparison_grid(self, results):
        """Create comparison grid of all model results"""
        
        print("📊 CREATING COMPREHENSIVE MODEL COMPARISON")
        print("🎯 Method: Side-by-side grid comparison")
        print("📈 Goal: Visual analysis of all model performances")
        print()
        
        try:
            # Load original for comparison
            if self.bg_removed_path.exists():
                original = Image.open(self.bg_removed_path)
            else:
                original = Image.open(self.enhanced_face_path)
            
            # Prepare images for grid
            grid_size = 512
            images_for_grid = [("Original", original)]
            
            for method, path in results:
                if path and path.exists():
                    img = Image.open(path)
                    images_for_grid.append((method.replace('_', ' ').title(), img))
            
            # Calculate grid dimensions
            total_images = len(images_for_grid)
            cols = min(3, total_images)
            rows = (total_images + cols - 1) // cols
            
            # Create comparison grid
            grid_width = cols * grid_size
            grid_height = rows * (grid_size + 30)  # Extra space for labels
            
            comparison_grid = Image.new("RGB", (grid_width, grid_height), (255, 255, 255))
            
            # Add images to grid
            for i, (method, img) in enumerate(images_for_grid):
                row = i // cols
                col = i % cols
                
                # Resize image
                img_resized = img.resize((grid_size, grid_size), Image.Resampling.LANCZOS)
                
                # Calculate position
                x = col * grid_size
                y = row * (grid_size + 30)
                
                # Paste image
                comparison_grid.paste(img_resized, (x, y))
                
                # Add label (simplified - would need PIL font for proper text)
                # For now, just paste the image without text overlay
            
            # Save comparison grid
            timestamp = int(time.time())
            grid_path = self.output_dir / f"MODEL_COMPARISON_GRID_{timestamp}.png"
            comparison_grid.save(grid_path, "PNG", optimize=True)
            
            print(f"📊 Model comparison grid saved: {grid_path}")
            return grid_path
            
        except Exception as e:
            print(f"❌ Comparison grid error: {e}")
            return None
    
    def analyze_model_performance(self, results):
        """Analyze and score model performance"""
        
        print("📈 ANALYZING MODEL PERFORMANCE")
        print("🔍 Method: Image quality and alignment analysis")
        print("🎯 Goal: Identify best performing models")
        print()
        
        analysis = {
            "total_models_tested": len(results),
            "successful_generations": 0,
            "model_scores": {}
        }
        
        for method, path in results:
            if path and path.exists():
                analysis["successful_generations"] += 1
                
                try:
                    # Basic image analysis
                    img = Image.open(path)
                    width, height = img.size
                    
                    # Calculate basic quality metrics
                    img_array = np.array(img)
                    
                    # Color variance (higher = more detailed)
                    color_variance = np.var(img_array)
                    
                    # Edge density (skull should have distinct edges)
                    gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
                    edges = cv2.Canny(gray, 50, 150)
                    edge_density = np.sum(edges > 0) / (width * height)
                    
                    # Simple quality score
                    quality_score = (color_variance / 10000) + (edge_density * 100)
                    
                    analysis["model_scores"][method] = {
                        "dimensions": f"{width}x{height}",
                        "color_variance": float(color_variance),
                        "edge_density": float(edge_density),
                        "quality_score": float(quality_score),
                        "file_size": path.stat().st_size
                    }
                    
                    print(f"📊 {method}: Quality score {quality_score:.2f}")
                    
                except Exception as e:
                    print(f"❌ Analysis error for {method}: {e}")
                    analysis["model_scores"][method] = {"error": str(e)}
        
        # Save analysis
        analysis_file = self.output_dir / f"model_performance_analysis_{int(time.time())}.json"
        with open(analysis_file, 'w') as f:
            json.dump(analysis, f, indent=2)
        
        print(f"📈 Performance analysis saved: {analysis_file}")
        return analysis
    
    def create_advanced_model_exploration_campaign(self):
        """Create comprehensive model exploration campaign"""
        
        print("🔬" + "="*70 + "🔬")
        print("🚀     ADVANCED MODEL EXPLORATION CAMPAIGN           🚀")
        print("🔬     Multiple Cutting-Edge Models + Data Analysis  🔬")
        print("📊     Professional Photo Editing + Medical Imaging  📊")
        print("🔬" + "="*70 + "🔬")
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
        
        # Test Model 1: FLUX Schnell
        print("MODEL 1: FLUX Schnell")
        print("-" * 18)
        flux_schnell_result = self.test_flux_schnell_model(base_face)
        if flux_schnell_result:
            results.append(("flux_schnell", flux_schnell_result))
        
        time.sleep(3)
        
        # Test Model 2: PhotoMaker
        print("\nMODEL 2: PhotoMaker")
        print("-" * 16)
        photomaker_result = self.test_photomaker_model(base_face)
        if photomaker_result:
            results.append(("photomaker", photomaker_result))
        
        time.sleep(3)
        
        # Test Model 3: Stable Diffusion 3
        print("\nMODEL 3: Stable Diffusion 3")
        print("-" * 24)
        sd3_result = self.test_stable_diffusion_3_model(base_face)
        if sd3_result:
            results.append(("stable_diffusion_3", sd3_result))
        
        time.sleep(3)
        
        # Test Model 4: Ideogram
        print("\nMODEL 4: Ideogram")
        print("-" * 14)
        ideogram_result = self.test_ideogram_model(base_face)
        if ideogram_result:
            results.append(("ideogram", ideogram_result))
        
        time.sleep(3)
        
        # Test Model 5: Recraft
        print("\nMODEL 5: Recraft")
        print("-" * 13)
        recraft_result = self.test_recraft_model(base_face)
        if recraft_result:
            results.append(("recraft", recraft_result))
        
        # Analysis and Comparison
        print(f"\nANALYSIS: Model Performance & Comparison")
        print("-" * 36)
        
        if results:
            # Create comparison grid
            comparison_grid = self.create_comprehensive_comparison_grid(results)
            
            # Analyze performance
            performance_analysis = self.analyze_model_performance(results)
            
            # Display comprehensive results
            print(f"\n🏆" + "="*70 + "🏆")
            print(f"🔬     ADVANCED MODEL EXPLORATION COMPLETE!          🔬")
            print(f"🏆" + "="*70 + "🏆")
            
            print(f"\n✅ Models tested: {len(results)}")
            print(f"✅ Successful generations: {performance_analysis['successful_generations']}")
            print(f"📁 All files in: {self.output_dir}/")
            print()
            
            # Show model results
            for i, (method, path) in enumerate(results, 1):
                print(f"🚀 Model {i}: {method.replace('_', ' ').upper()}")
                print(f"   📁 Result: {path.name}")
                if method in performance_analysis["model_scores"]:
                    score_data = performance_analysis["model_scores"][method]
                    if "quality_score" in score_data:
                        print(f"   📊 Quality score: {score_data['quality_score']:.2f}")
                        print(f"   📐 Dimensions: {score_data['dimensions']}")
                print()
            
            print(f"🔬 ADVANCED MODEL FEATURES:")
            print("✅ FLUX SCHNELL - Fast, stable generation")
            print("✅ PHOTOMAKER - Professional photo editing")
            print("✅ STABLE DIFFUSION 3 - Latest SD technology")
            print("✅ IDEOGRAM - Creative transformations")
            print("✅ RECRAFT - Professional image manipulation")
            print("✅ PERFORMANCE ANALYSIS - Quality scoring")
            print("✅ COMPARISON GRID - Visual model comparison")
            
            print(f"\n📊 MODEL EXPLORATION ADVANTAGES:")
            print("• Multiple cutting-edge AI models tested")
            print("• Professional photo editing approaches")
            print("• Data-driven performance analysis")
            print("• Visual comparison for best selection")
            
            return {
                "total_models": len(results),
                "successful_models": performance_analysis['successful_generations'],
                "results": results,
                "comparison_grid": comparison_grid,
                "performance_analysis": performance_analysis
            }
        else:
            print("\n❌ No successful model generations")
            return None

def main():
    """Main function"""
    
    explorer = AdvancedModelExplorer()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "create":
            # Create complete model exploration campaign
            explorer.create_advanced_model_exploration_campaign()
        else:
            print("❌ Unknown command")
    else:
        print("🔬 Advanced Model Explorer & Data Analysis")
        print("🚀 Multiple cutting-edge models + professional approaches")
        print()
        print("Commands:")
        print("  python advanced_model_explorer.py create  # Complete exploration")
        print()
        print("🎯 Goal: Find the best model for perfect skull-face alignment")

if __name__ == "__main__":
    main()
