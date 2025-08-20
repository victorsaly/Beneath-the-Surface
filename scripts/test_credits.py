#!/usr/bin/env python3
"""
🧪 Test Replicate with Low-Cost Models
Try different models to test credits and find working options
"""

import os
import sys
import time
try:
    import replicate
except ImportError:
    print("❌ Replicate not installed")
    sys.exit(1)

def test_basic_model():
    """Test with a very basic/cheap model first"""
    
    api_token = os.getenv('REPLICATE_API_TOKEN')
    if not api_token:
        print("❌ No API token")
        return False
    
    print("🧪 Testing with basic model...")
    
    try:
        # Try a very simple, cheap model first
        output = replicate.run(
            "stability-ai/stable-diffusion:db21e45d3f7023abc2a46ee38a23973f6dce16bb082a930b0c49861f96d1e5bf",
            input={
                "prompt": "a simple test image",
                "num_inference_steps": 20,
                "guidance_scale": 7.5,
                "width": 512,
                "height": 512
            }
        )
        
        if output:
            print("✅ Basic model test successful!")
            print(f"🔗 Result: {output[0] if isinstance(output, list) else output}")
            return True
        else:
            print("❌ No output from basic model")
            return False
            
    except Exception as e:
        print(f"❌ Basic model test failed: {e}")
        if "credit" in str(e).lower():
            print("💳 Still insufficient credits")
        return False

def test_img2img_model(image_path):
    """Test with img2img model"""
    
    if not os.path.exists(image_path):
        print(f"❌ Image not found: {image_path}")
        return False
    
    print("🎨 Testing img2img model...")
    
    try:
        with open(image_path, "rb") as image_file:
            output = replicate.run(
                "stability-ai/stable-diffusion:27b93a2413e7f36cd83da926f365628db72731618c63089a82e503cde0b01e85",
                input={
                    "image": image_file,
                    "prompt": "professional portrait with transparent skull overlay",
                    "num_inference_steps": 20,  # Reduced for lower cost
                    "guidance_scale": 7.0,
                    "strength": 0.3,
                    "width": 512,  # Smaller for lower cost
                    "height": 512
                }
            )
        
        if output:
            print("✅ Img2img test successful!")
            result_url = output[0] if isinstance(output, list) else output
            print(f"🔗 Result: {result_url}")
            
            # Download result
            import requests
            response = requests.get(result_url)
            if response.status_code == 200:
                with open("test_skull_result.png", "wb") as f:
                    f.write(response.content)
                print("📁 Test result saved: test_skull_result.png")
            
            return True
        else:
            print("❌ No output from img2img model")
            return False
            
    except Exception as e:
        print(f"❌ Img2img test failed: {e}")
        if "credit" in str(e).lower():
            print("💳 Still insufficient credits")
        return False

def main():
    print("🧪 REPLICATE CREDIT TEST")
    print("=" * 40)
    
    # Test 1: Basic text-to-image
    print("\n🔬 Test 1: Basic text-to-image model")
    basic_success = test_basic_model()
    
    if basic_success:
        print("\n🔬 Test 2: Img2img skull overlay")
        img2img_success = test_img2img_model("../assets/faces/Image.jpeg")
        
        if img2img_success:
            print("\n🎉 SUCCESS! Credits are working!")
            print("🚀 Ready for full Shutterstock-quality generation!")
            print("▶️  Run: python shutterstock_generator.py faces/Image.jpeg half_skull")
        else:
            print("\n⚠️  Basic model works, but img2img needs more credits")
    else:
        print("\n💳 Credits not yet active. Please:")
        print("1. Check: https://replicate.com/account/billing#billing")
        print("2. Wait 2-5 minutes for payment processing")
        print("3. Try again")
        
    print(f"\n⏰ Test completed at: {time.strftime('%H:%M:%S')}")

if __name__ == "__main__":
    main()
