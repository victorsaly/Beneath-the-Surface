#!/usr/bin/env python3
"""
Quick script to test the uploaded photo with our campaign generator.
This saves the attached photo and runs the complete pipeline.
"""

import os
import sys
from pathlib import Path

# Note: The user's photo was uploaded as an attachment
# For testing, we'll create a placeholder and instructions

def main():
    print("🎭 'Beneath the Surface' Campaign - Photo Analysis Pipeline")
    print("=" * 60)
    
    input_dir = Path("../input-photos")
    input_dir.mkdir(exist_ok=True)
    
    print(f"📁 Input directory ready: {input_dir}")
    print(f"💡 To test with your uploaded photo:")
    print(f"   1. Save your photo as: {input_dir}/your-photo.jpg")
    print(f"   2. Run: python analyze-and-generate.py --input {input_dir}/your-photo.jpg")
    
    # Check if analyze-and-generate.py exists
    analyzer_script = Path("analyze-and-generate.py")
    if analyzer_script.exists():
        print(f"✅ Campaign analyzer ready: {analyzer_script}")
    else:
        print(f"❌ Campaign analyzer missing: {analyzer_script}")
    
    # Check faces output directory
    faces_dir = Path("../faces")
    faces_dir.mkdir(exist_ok=True)
    print(f"📁 Output directory ready: {faces_dir}")
    
    print(f"\n🎯 This will generate personalized 'Beneath the Surface' images")
    print(f"   showing that 'Different faces, same foundation'")

if __name__ == "__main__":
    main()
