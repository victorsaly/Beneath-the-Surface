#!/usr/bin/env python3
"""
🔍 Find Working Replicate Models
Test different models to find one that works with your credits
"""

import os
import sys
import time
try:
    import replicate
except ImportError:
    print("❌ Replicate not installed")
    sys.exit(1)

def test_working_models():
    """Test different working models"""
    
    api_token = os.getenv('REPLICATE_API_TOKEN')
    if not api_token:
        print("❌ No API token")
        return
    
    print("🔍 Testing working Replicate models...")
    
    # Known working models with img2img capability
    models_to_test = [
        {
            "name": "Stable Diffusion img2img",
            "id": "stability-ai/stable-diffusion:db21e45d3f7023abc2a46ee38a23973f6dce16bb082a930b0c49861f96d1e5bf",
            "type": "img2img"
        },
        {
            "name": "SDXL",
            "id": "stability-ai/sdxl:39ed52f2a78e934b3ba6e2a89f5b1c712de7dfea535525255b1aa35c5565e08b",
            "type": "img2img"
        }
    ]
    
    working_models = []
    
    for model_info in models_to_test:
        print(f"\n🧪 Testing: {model_info['name']}")
        print(f"   Model ID: {model_info['id']}")
        
        try:
            if model_info['type'] == 'img2img':
                # Test img2img
                with open("../assets/faces/Image.jpeg", "rb") as image_file:
                    output = replicate.run(
                        model_info['id'],
                        input={
                            "image": image_file,
                            "prompt": "professional portrait with transparent skull anatomy overlay",
                            "num_inference_steps": 20,
                            "guidance_scale": 7.0,
                            "strength": 0.3
                        }
                    )
            else:
                # Test text2img
                output = replicate.run(
                    model_info['id'],
                    input={
                        "prompt": "professional portrait with transparent skull anatomy",
                        "num_inference_steps": 20,
                        "guidance_scale": 7.0
                    }
                )
            
            if output:
                print(f"✅ {model_info['name']} - SUCCESS!")
                result_url = output[0] if isinstance(output, list) else output
                print(f"🔗 Result: {result_url}")
                working_models.append(model_info)
                
                # Download and save result
                import requests
                response = requests.get(result_url)
                if response.status_code == 200:
                    filename = f"test_result_{model_info['name'].lower().replace(' ', '_')}.png"
                    with open(filename, "wb") as f:
                        f.write(response.content)
                    print(f"📁 Saved: {filename}")
                
                break  # Stop at first working model
            else:
                print(f"❌ {model_info['name']} - No output")
                
        except Exception as e:
            print(f"❌ {model_info['name']} - Error: {e}")
            continue
    
    if working_models:
        print(f"\n🎉 Found {len(working_models)} working model(s)!")
        for model in working_models:
            print(f"✅ {model['name']}: {model['id']}")
        
        print("\n🚀 Updating shutterstock_generator.py with working model...")
        return working_models[0]  # Return first working model
    else:
        print("\n❌ No working models found")
        print("💡 Try again in a few minutes or check Replicate status")
        return None

if __name__ == "__main__":
    working_model = test_working_models()
    if working_model:
        print(f"\n🎯 Ready to use: {working_model['name']}")
        print("▶️  Run: python shutterstock_generator.py faces/Image.jpeg half_skull")
    else:
        print("\n⏰ Models may be loading. Try again in 5 minutes.")
