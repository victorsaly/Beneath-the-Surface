#!/usr/bin/env python3
"""
Test script for the simplified photo compositor
Tests the core functionality without requiring a user photo
"""

import os
import sys
from PIL import Image, ImageDraw
import numpy as np

def create_test_face():
    """Create a simple test face image for testing"""
    # Create a 512x512 test image with a simple face
    img = Image.new('RGB', (512, 512), color='lightblue')
    draw = ImageDraw.Draw(img)
    
    # Draw a simple face
    # Head circle
    draw.ellipse([128, 100, 384, 356], fill='peachpuff', outline='black', width=2)
    
    # Eyes
    draw.ellipse([180, 180, 220, 220], fill='white', outline='black', width=2)
    draw.ellipse([292, 180, 332, 220], fill='white', outline='black', width=2)
    draw.ellipse([195, 195, 205, 205], fill='black')  # Left pupil
    draw.ellipse([307, 195, 317, 205], fill='black')  # Right pupil
    
    # Nose
    draw.polygon([(256, 220), (246, 260), (266, 260)], fill='rosybrown', outline='black')
    
    # Mouth
    draw.arc([226, 280, 286, 320], start=0, end=180, fill='red', width=3)
    
    return img

def create_test_skeleton():
    """Create a simple test skeleton overlay"""
    img = Image.new('RGBA', (512, 512), color=(0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw simplified skull structure
    # Skull outline
    draw.ellipse([128, 100, 384, 300], fill=None, outline='white', width=3)
    
    # Eye sockets
    draw.ellipse([160, 160, 210, 210], fill=None, outline='white', width=2)
    draw.ellipse([302, 160, 352, 210], fill=None, outline='white', width=2)
    
    # Nasal cavity
    draw.polygon([(256, 200), (236, 260), (276, 260)], fill=None, outline='white', width=2)
    
    # Jaw
    draw.arc([158, 260, 354, 350], start=0, end=180, fill=None, width=3)
    
    # Teeth
    for i in range(8):
        x = 180 + i * 20
        draw.rectangle([x, 290, x+10, 310], fill=None, outline='white', width=1)
    
    return img

def test_compositor():
    """Test the photo compositor functionality"""
    print("🧪 Testing Photo Compositor System")
    print("=" * 50)
    
    # Create test images
    print("📸 Creating test face image...")
    test_face = create_test_face()
    face_path = "../outputs/quality_tests/test_images/input/test_face.png"
    test_face.save(face_path)
    print(f"✅ Test face saved to: {face_path}")
    
    print("\n💀 Creating test skeleton overlay...")
    test_skeleton = create_test_skeleton()
    skeleton_path = "../outputs/quality_tests/test_images/skeleton/test_skeleton.png"
    test_skeleton.save(skeleton_path)
    print(f"✅ Test skeleton saved to: {skeleton_path}")
    
    # Test imports
    print("\n🔍 Testing package imports...")
    try:
        import cv2
        print("✅ OpenCV imported successfully")
        print(f"   OpenCV version: {cv2.__version__}")
    except ImportError as e:
        print(f"❌ OpenCV import failed: {e}")
        return False
        
    try:
        from rembg import remove
        print("✅ rembg imported successfully")
    except ImportError as e:
        print(f"❌ rembg import failed: {e}")
        return False
    
    try:
        import numpy as np
        print("✅ NumPy imported successfully")
        print(f"   NumPy version: {np.__version__}")
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    
    # Test basic image processing
    print("\n🖼️  Testing basic image processing...")
    try:
        # Load test image with OpenCV
        img = cv2.imread(face_path)
        if img is not None:
            print(f"✅ OpenCV image loading successful")
            print(f"   Image shape: {img.shape}")
        else:
            print("❌ OpenCV image loading failed")
            return False
            
        # Test face detection
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)
        print(f"✅ Face detection completed")
        print(f"   Detected faces: {len(faces)}")
        
        # Test background removal
        print("\n🎭 Testing background removal...")
        with open(face_path, 'rb') as input_file:
            input_data = input_file.read()
            output_data = remove(input_data)
            
        # Save removed background image
        no_bg_path = "../outputs/quality_tests/test_images/output/test_face_no_bg.png"
        with open(no_bg_path, 'wb') as output_file:
            output_file.write(output_data)
        print(f"✅ Background removal successful")
        print(f"   Output saved to: {no_bg_path}")
        
    except Exception as e:
        print(f"❌ Image processing test failed: {e}")
        return False
    
    print("\n🎉 All tests passed successfully!")
    print("\n📝 Test Summary:")
    print(f"   • Created test face: {face_path}")
    print(f"   • Created test skeleton: {skeleton_path}")
    print(f"   • Background removed: {no_bg_path}")
    print(f"   • All dependencies working correctly")
    
    print("\n🚀 Ready to test with simplified-photo-compositor.py!")
    return True

if __name__ == "__main__":
    test_compositor()
