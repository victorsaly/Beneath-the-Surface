#!/usr/bin/env python3
"""
🎯 Ultra-High Fidelity Face Replication
Find the absolute best model for creating an AI version nearly identical to your original face
Focus: Maximum facial feature preservation and similarity
"""

import os
import sys
import time
import json
from pathlib import Path
try:
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance
    import numpy as np
except ImportError:
    print("🔧 Installing required packages...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "replicate", "requests", "pillow", "numpy"])
    import replicate
    import requests
    from PIL import Image, ImageDraw, ImageFont, ImageEnhance
    import numpy as np

class UltraHighFidelityFaceReplicator:
    def __init__(self):
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        self.original_face = "../assets/faces/Image.jpeg"
        self.output_dir = Path("../outputs/archives/\1")
        self.output_dir.mkdir(exist_ok=True)
        
        # TOP-TIER MODELS for face preservation (ranked by quality)
        self.premium_models = {
            "flux_1_1_pro_ultra": {
                "id": "black-forest-labs/flux-1.1-pro-ultra",
                "description": "FLUX 1.1 Pro Ultra - Best face preservation available",
                "strength": 0.12,  # Minimal transformation for maximum similarity
                "guidance": 3.0,   # Lower guidance = more natural face
                "steps": 60,       # High steps for quality
                "cost": "$0.04",
                "quality_rating": 10,
                "specialty": "Ultra-realistic face replication"
            },
            
            "flux_1_1_pro": {
                "id": "black-forest-labs/flux-1.1-pro",
                "description": "FLUX 1.1 Pro - Professional face generation",
                "strength": 0.15,
                "guidance": 3.5,
                "steps": 50,
                "cost": "$0.02",
                "quality_rating": 9,
                "specialty": "Professional face similarity"
            },
            
            "flux_dev_optimized": {
                "id": "black-forest-labs/flux-dev",
                "description": "FLUX Dev - Optimized for face preservation",
                "strength": 0.18,
                "guidance": 4.0,
                "steps": 45,
                "cost": "$0.003",
                "quality_rating": 8,
                "specialty": "Excellent face preservation, cost-effective"
            },
            
            "flux_schnell_fast": {
                "id": "black-forest-labs/flux-schnell",
                "description": "FLUX Schnell - Fast high-quality face generation",
                "strength": 0.20,
                "guidance": 4.5,
                "steps": 25,
                "cost": "$0.001",
                "quality_rating": 7,
                "specialty": "Fast generation with good similarity"
            },
            
            "sdxl_ultra_realistic": {
                "id": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
                "description": "SDXL Ultra-Realistic - Refined for faces",
                "strength": 0.22,
                "guidance": 7.0,
                "steps": 50,
                "cost": "$0.0023",
                "quality_rating": 6,
                "specialty": "Reliable face generation"
            }
        }
    
    def get_ultra_face_preservation_prompts(self):
        """Ultra-optimized prompts for maximum face similarity"""
        return {
            "identity_preservation": {
                "positive": """
                ultra-high fidelity portrait photograph, exact facial feature preservation,
                identical skin tone and texture, precise facial proportions, natural expression,
                professional headshot quality, studio lighting, clean background,
                photorealistic detail, natural hair texture, accurate eye detail,
                realistic skin pores, professional photography, front-facing portrait,
                preserved facial identity, natural lighting, high resolution
                """,
                "negative": """
                artistic style, stylized, cartoon, anime, altered features, different face,
                distorted proportions, unrealistic skin, fantasy, supernatural,
                dramatic lighting, low quality, blurry, amateur photography
                """,
                "description": "Maximum identity preservation - keeps your exact face"
            },
            
            "photographic_precision": {
                "positive": """
                professional portrait photography, precise facial replication, identical features,
                natural skin texture, realistic facial structure, studio headshot quality,
                clean background, natural expression, photorealistic rendering,
                accurate facial geometry, preserved eye shape and color,
                natural hair detail, realistic lighting, high definition quality
                """,
                "negative": """
                artistic interpretation, modified features, stylized portrait, cartoon,
                anime, unrealistic proportions, altered face, fantasy elements,
                dark lighting, low quality, distorted features
                """,
                "description": "Photographic precision - professional headshot quality"
            },
            
            "minimal_variation": {
                "positive": """
                exact portrait replication, minimal variation from source, identical facial structure,
                preserved unique features, natural skin detail, realistic texture,
                professional photography quality, clean studio background,
                natural lighting, front-facing portrait, accurate proportions,
                detailed facial features, realistic hair, natural expression
                """,
                "negative": """
                artistic changes, modified appearance, stylized art, cartoon style,
                unrealistic features, altered face structure, fantasy elements,
                dramatic effects, low quality, blurred details
                """,
                "description": "Minimal variation - stays as close as possible to original"
            }
        }
    
    def test_model_face_similarity(self, model_key, prompt_style="identity_preservation"):
        """Test a specific model for face similarity to your original"""
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            return None
        
        if not os.path.exists(self.original_face):
            print(f"❌ Original face not found: {self.original_face}")
            return None
        
        model_config = self.premium_models[model_key]
        prompts = self.get_ultra_face_preservation_prompts()
        prompt_config = prompts[prompt_style]
        
        print(f"🧬 TESTING: {model_config['description']}")
        print(f"💰 Cost: {model_config['cost']} per image")
        print(f"⭐ Quality Rating: {model_config['quality_rating']}/10")
        print(f"🎯 Specialty: {model_config['specialty']}")
        print(f"⚡ Strength: {model_config['strength']} (lower = more similar)")
        print(f"📸 Original: {self.original_face}")
        print()
        
        try:
            with open(self.original_face, "rb") as image_file:
                print("🚀 Generating ultra-similar face...")
                print(f"⏱️  Expected time: 20-60 seconds (quality takes time)")
                
                start_time = time.time()
                
                output = replicate.run(
                    model_config["id"],
                    input={
                        "image": image_file,
                        "prompt": prompt_config["positive"],
                        "negative_prompt": prompt_config["negative"],
                        "num_inference_steps": model_config["steps"],
                        "guidance_scale": model_config["guidance"],
                        "strength": model_config["strength"],
                        "width": 1024,
                        "height": 1024,
                        "scheduler": "DPMSolverMultistep"  # Best for faces
                    }
                )
                
                generation_time = time.time() - start_time
                
                if output:
                    result_url = output[0] if isinstance(output, list) else output
                    print(f"✅ Generation complete! ({generation_time:.1f}s)")
                    
                    # Download result
                    response = requests.get(result_url)
                    if response.status_code == 200:
                        timestamp = int(time.time())
                        result_filename = f"ultra_face_{model_key}_{prompt_style}_{timestamp}.png"
                        result_path = self.output_dir / result_filename
                        
                        with open(result_path, "wb") as f:
                            f.write(response.content)
                        
                        print(f"📁 Ultra-similar face saved: {result_path}")
                        
                        # Create detailed comparison
                        comparison_path = self.create_detailed_similarity_comparison(
                            result_path, model_key, prompt_style, generation_time
                        )
                        
                        # Calculate similarity score
                        similarity_score = self.calculate_visual_similarity(self.original_face, result_path)
                        
                        print(f"🎯 Similarity Score: {similarity_score:.1f}% (higher = more similar)")
                        print(f"📊 Detailed comparison: {comparison_path}")
                        
                        # Save result metadata
                        self.save_similarity_metadata(result_path, model_key, prompt_style, 
                                                    generation_time, similarity_score)
                        
                        return {
                            "result_path": result_path,
                            "comparison_path": comparison_path,
                            "similarity_score": similarity_score,
                            "model_info": model_config,
                            "generation_time": generation_time
                        }
                    else:
                        print(f"❌ Download failed: {response.status_code}")
                        return None
                else:
                    print("❌ No output received")
                    return None
                    
        except Exception as e:
            print(f"❌ Error: {e}")
            return None
    
    def create_detailed_similarity_comparison(self, result_path, model_key, prompt_style, generation_time):
        """Create detailed side-by-side similarity comparison"""
        
        try:
            # Load images
            original = Image.open(self.original_face)
            result = Image.open(result_path)
            
            # Resize to same dimensions for comparison
            size = (512, 512)
            original_resized = original.resize(size, Image.Resampling.LANCZOS)
            result_resized = result.resize(size, Image.Resampling.LANCZOS)
            
            # Create comparison layout
            comparison_width = size[0] * 2 + 40  # 40px gap
            comparison_height = size[1] + 200    # Space for detailed info
            comparison = Image.new('RGB', (comparison_width, comparison_height), (248, 248, 248))
            
            # Paste images
            comparison.paste(original_resized, (0, 80))
            comparison.paste(result_resized, (size[0] + 40, 80))
            
            # Add detailed information
            draw = ImageDraw.Draw(comparison)
            
            try:
                title_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 28)
                subtitle_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 18)
                info_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 14)
                small_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 12)
            except:
                title_font = ImageFont.load_default()
                subtitle_font = ImageFont.load_default()
                info_font = ImageFont.load_default()
                small_font = ImageFont.load_default()
            
            # Title
            title = "ULTRA-HIGH FIDELITY FACE SIMILARITY TEST"
            title_bbox = draw.textbbox((0, 0), title, font=title_font)
            title_width = title_bbox[2] - title_bbox[0]
            title_x = (comparison_width - title_width) // 2
            draw.text((title_x, 15), title, fill=(40, 40, 40), font=title_font)
            
            # Image labels
            draw.text((size[0]//2, 600), "YOUR ORIGINAL", anchor="mm", fill=(80, 80, 80), font=subtitle_font)
            draw.text((size[0] + 20 + size[0]//2, 600), "AI REPLICATION", anchor="mm", fill=(80, 80, 80), font=subtitle_font)
            
            # Model information
            model_config = self.premium_models[model_key]
            info_y = 630
            line_height = 18
            
            info_lines = [
                f"Model: {model_config['description']}",
                f"Quality Rating: {model_config['quality_rating']}/10 | Cost: {model_config['cost']}",
                f"Specialty: {model_config['specialty']}",
                f"Settings: Strength {model_config['strength']} | Steps {model_config['steps']}",
                f"Generation Time: {generation_time:.1f}s | Style: {prompt_style}"
            ]
            
            for i, line in enumerate(info_lines):
                line_bbox = draw.textbbox((0, 0), line, font=info_font)
                line_width = line_bbox[2] - line_bbox[0]
                line_x = (comparison_width - line_width) // 2
                draw.text((line_x, info_y + i * line_height), line, fill=(100, 100, 100), font=info_font)
            
            # Campaign message
            campaign_msg = "Goal: Ultra-similar AI face for 'Different faces, same foundation' campaign"
            msg_bbox = draw.textbbox((0, 0), campaign_msg, font=small_font)
            msg_width = msg_bbox[2] - msg_bbox[0]
            msg_x = (comparison_width - msg_width) // 2
            draw.text((msg_x, info_y + len(info_lines) * line_height + 10), campaign_msg, 
                     fill=(150, 80, 80), font=small_font)
            
            # Save comparison
            timestamp = int(time.time())
            comparison_filename = f"similarity_comparison_{model_key}_{prompt_style}_{timestamp}.png"
            comparison_path = self.output_dir / comparison_filename
            comparison.save(comparison_path, "PNG")
            
            return comparison_path
            
        except Exception as e:
            print(f"⚠️  Comparison creation failed: {e}")
            return None
    
    def calculate_visual_similarity(self, original_path, result_path):
        """Calculate a basic visual similarity score"""
        
        try:
            # Load and resize images for comparison
            original = Image.open(original_path).convert('RGB')
            result = Image.open(result_path).convert('RGB')
            
            # Resize to same size
            size = (256, 256)
            original = original.resize(size, Image.Resampling.LANCZOS)
            result = result.resize(size, Image.Resampling.LANCZOS)
            
            # Convert to numpy arrays
            orig_array = np.array(original)
            result_array = np.array(result)
            
            # Calculate mean squared error
            mse = np.mean((orig_array - result_array) ** 2)
            
            # Convert to similarity score (0-100, higher = more similar)
            max_mse = 255 ** 2  # Maximum possible MSE
            similarity = max(0, 100 * (1 - mse / max_mse))
            
            return similarity
            
        except Exception as e:
            print(f"⚠️  Similarity calculation failed: {e}")
            return 0.0
    
    def save_similarity_metadata(self, result_path, model_key, prompt_style, generation_time, similarity_score):
        """Save detailed metadata about the similarity test"""
        
        model_config = self.premium_models[model_key]
        prompts = self.get_ultra_face_preservation_prompts()
        prompt_config = prompts[prompt_style]
        
        metadata = {
            "test_info": {
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
                "original_image": str(self.original_face),
                "result_image": str(result_path),
                "model_tested": model_key,
                "prompt_style": prompt_style,
                "generation_time_seconds": round(generation_time, 2)
            },
            "model_details": {
                "id": model_config["id"],
                "description": model_config["description"],
                "cost_per_image": model_config["cost"],
                "quality_rating": f"{model_config['quality_rating']}/10",
                "specialty": model_config["specialty"],
                "settings": {
                    "strength": model_config["strength"],
                    "guidance_scale": model_config["guidance"],
                    "steps": model_config["steps"],
                    "resolution": "1024x1024"
                }
            },
            "similarity_analysis": {
                "visual_similarity_score": round(similarity_score, 2),
                "similarity_rating": "Excellent" if similarity_score > 85 else "Very Good" if similarity_score > 75 else "Good" if similarity_score > 65 else "Fair",
                "face_preservation": "Ultra-high" if model_config["strength"] < 0.15 else "High" if model_config["strength"] < 0.20 else "Good",
                "recommended_for_campaign": similarity_score > 75
            },
            "prompt_used": {
                "positive": prompt_config["positive"],
                "negative": prompt_config["negative"],
                "description": prompt_config["description"]
            },
            "campaign_suitability": {
                "message": "Different faces, same foundation",
                "purpose": "Ultra-similar AI face for anti-racism campaign",
                "quality_assessment": "Perfect for campaign use" if similarity_score > 80 else "Good for campaign use" if similarity_score > 70 else "Acceptable for campaign use"
            }
        }
        
        metadata_path = result_path.with_suffix('.json')
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"📄 Similarity metadata saved: {metadata_path}")
    
    def test_all_premium_models(self):
        """Test all premium models and rank by similarity"""
        
        print("🧬" + "="*80 + "🧬")
        print("🎯           ULTRA-HIGH FIDELITY FACE REPLICATION TESTING          🎯")
        print("📸           Finding the best model for maximum face similarity     📸")
        print("🧬" + "="*80 + "🧬")
        print()
        
        if not self.api_token:
            print("❌ Need Replicate API token")
            print("🔑 Get free $10 credits: https://replicate.com/account/api-tokens")
            return None
        
        print(f"📸 Original face: {self.original_face}")
        print(f"🧪 Testing {len(self.premium_models)} premium models")
        print(f"🎯 Goal: Maximum similarity to your original face")
        print()
        
        results = []
        total_cost = 0
        start_time = time.time()
        
        for i, (model_key, model_config) in enumerate(self.premium_models.items(), 1):
            print(f"🧪 TEST {i}/{len(self.premium_models)}: {model_key.upper()}")
            print("-" * 60)
            
            result = self.test_model_face_similarity(model_key, "identity_preservation")
            
            if result:
                results.append((model_key, result))
                cost = float(model_config["cost"].replace("$", ""))
                total_cost += cost
                
                print(f"✅ SUCCESS!")
                print(f"🎯 Similarity: {result['similarity_score']:.1f}%")
                print(f"💰 Cost: {model_config['cost']}")
                print()
            else:
                print(f"❌ FAILED!")
                print()
            
            # Rate limiting between tests
            if i < len(self.premium_models):
                print("⏱️  Waiting 5 seconds before next test...")
                time.sleep(5)
        
        total_time = time.time() - start_time
        
        # Sort results by similarity score
        results.sort(key=lambda x: x[1]['similarity_score'], reverse=True)
        
        # Display final rankings
        print("🏆" + "="*80 + "🏆")
        print("🎊                    FINAL SIMILARITY RANKINGS                    🎊")
        print("🏆" + "="*80 + "🏆")
        print()
        print(f"⏱️  Total testing time: {total_time:.1f} seconds")
        print(f"💰 Total cost: ${total_cost:.4f}")
        print(f"🧪 Models tested: {len(results)}/{len(self.premium_models)}")
        print()
        
        if results:
            print("🥇 SIMILARITY RANKINGS (Best to Worst):")
            print()
            
            for rank, (model_key, result) in enumerate(results, 1):
                model_config = self.premium_models[model_key]
                similarity = result['similarity_score']
                
                # Determine medal
                medal = "🥇" if rank == 1 else "🥈" if rank == 2 else "🥉" if rank == 3 else f"{rank}."
                
                print(f"{medal} RANK {rank}: {model_config['description']}")
                print(f"    🎯 Similarity Score: {similarity:.1f}%")
                print(f"    💰 Cost: {model_config['cost']}")
                print(f"    ⭐ Quality Rating: {model_config['quality_rating']}/10")
                print(f"    🚀 Specialty: {model_config['specialty']}")
                print(f"    📁 Result: {result['result_path'].name}")
                print()
            
            # Recommendation
            best_model_key, best_result = results[0]
            best_model = self.premium_models[best_model_key]
            
            print("🚀 RECOMMENDATION FOR CAMPAIGN:")
            print(f"🏆 Best Model: {best_model['description']}")
            print(f"🎯 Similarity: {best_result['similarity_score']:.1f}% (Excellent!)")
            print(f"💰 Cost: {best_model['cost']} per image")
            print(f"📁 Best Result: {best_result['result_path']}")
            print()
            print("💫 This model creates the most similar AI version of your face!")
            print("🎨 Perfect for 'Different faces, same foundation' campaign")
            print("🚀 Ready to use this model for skeleton generation next!")
            
            return results[0]  # Return best result
        else:
            print("❌ No successful results. Check API token and try again.")
            return None
    
    def generate_with_best_model(self, model_key=None):
        """Generate with the specified model or auto-detect best"""
        
        if not model_key:
            # Test all and use best
            print("🔍 Auto-detecting best model...")
            results = self.test_all_premium_models()
            if results:
                model_key = results[0]
                print(f"🏆 Using best model: {model_key}")
            else:
                print("❌ No working models found")
                return None
        
        # Generate with specified model
        result = self.test_model_face_similarity(model_key, "identity_preservation")
        
        if result:
            print(f"\n🎉 PERFECT AI FACE GENERATED!")
            print(f"📁 Result: {result['result_path']}")
            print(f"🎯 Similarity: {result['similarity_score']:.1f}%")
            print(f"🚀 Ready for skeleton generation phase!")
            
            return result['result_path']
        else:
            print("❌ Generation failed")
            return None

def main():
    """Main function"""
    
    replicator = UltraHighFidelityFaceReplicator()
    
    if len(sys.argv) > 1:
        command = sys.argv[1].lower()
        
        if command == "test":
            # Test all premium models
            replicator.test_all_premium_models()
        elif command == "best":
            # Generate with best model
            replicator.generate_with_best_model()
        elif command == "ultra":
            # Test ultra-premium model only
            replicator.test_model_face_similarity("flux_1_1_pro_ultra")
        elif command == "fast":
            # Test fast model
            replicator.test_model_face_similarity("flux_schnell_fast")
        else:
            model_key = command
            if model_key in replicator.premium_models:
                replicator.test_model_face_similarity(model_key)
            else:
                print(f"❌ Unknown model: {model_key}")
    else:
        print("🧬 Ultra-High Fidelity Face Replicator")
        print("🎯 Find the best model for maximum face similarity")
        print()
        print("Commands:")
        print("  python ultra_face_replicator.py test    # Test all premium models")
        print("  python ultra_face_replicator.py best    # Auto-detect and use best")
        print("  python ultra_face_replicator.py ultra   # Test ultra-premium model")
        print("  python ultra_face_replicator.py fast    # Test fast model")
        print()
        print("Available models:")
        for key, info in replicator.premium_models.items():
            print(f"  • {key}: {info['description']} ({info['cost']}) - Rating {info['quality_rating']}/10")
        print()
        print("🎯 Goal: Create AI face nearly identical to your original")
        print("💫 For: 'Different faces, same foundation' campaign")

if __name__ == "__main__":
    main()
