#!/usr/bin/env python3
"""
🚀 Beneath the Surface - Campaign Production Launcher
Complete AI + Photo Compositing System for Anti-Racism Campaign

Usage:
    python launch_campaign.py --help                    # Show all options
    python launch_campaign.py user photo.jpg            # Process user photo
    python launch_campaign.py ai --profiles 3           # Generate AI faces  
    python launch_campaign.py demo                      # Run AI demo
    python launch_campaign.py validate                  # Test system
"""

import argparse
import subprocess
import sys
import os
from pathlib import Path

def print_banner():
    """Display campaign banner"""
    print("🎭" + "="*60 + "🎭")
    print("🌟        BENEATH THE SURFACE CAMPAIGN LAUNCHER        🌟")
    print("🤖        AI-Powered Anti-Racism Visual Campaign       🤖")
    print("💫        'Different faces, same foundation'           💫")
    print("🎭" + "="*60 + "🎭")
    print()

def check_environment():
    """Verify system readiness"""
    print("🔍 Checking system environment...")
    
    # Check virtual environment
    if sys.prefix == sys.base_prefix:
        print("⚠️  WARNING: Not in virtual environment")
        print("   Recommended: source venv/bin/activate")
    else:
        print("✅ Virtual environment active")
    
    # Check required files
    required_files = [
        '../enhanced-photo-compositor.py',
        'ai_face_compositor.py', 
        'demo_ai_compositor.py',
        'skeleton.png'
    ]
    
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file} - MISSING")
            return False
    
    print("🎯 System ready for campaign launch!")
    return True

def process_user_photo(photo_path, quality='enhanced'):
    """Process user uploaded photo"""
    print(f"📸 Processing user photo: {photo_path}")
    print(f"🎨 Quality level: {quality}")
    
    if not Path(photo_path).exists():
        print(f"❌ Photo not found: {photo_path}")
        return False
    
    compositor_map = {
        'basic': '../simplified-photo-compositor.py',
        'enhanced': '../enhanced-photo-compositor.py', 
        'professional': '../professional-photo-compositor.py'
    }
    
    compositor = compositor_map.get(quality, '../enhanced-photo-compositor.py')
    
    try:
        cmd = ['python', compositor, photo_path, 'skeleton.png']
        print(f"🚀 Running: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ User photo processed successfully!")
            print("📁 Check test_images/output/ for campaign image")
            return True
        else:
            print(f"❌ Processing failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def generate_ai_faces(num_profiles=3):
    """Generate AI faces with skeleton compositing"""
    print(f"🤖 Generating {num_profiles} AI campaign faces...")
    
    # Check for OpenAI API key
    if not os.getenv('OPENAI_API_KEY'):
        print("⚠️  No OpenAI API key found")
        print("📝 Set with: export OPENAI_API_KEY='your-key'")
        print("🎭 Running demo instead...")
        return run_ai_demo()
    
    try:
        cmd = ['python', 'ai_face_compositor.py', '--generate', str(num_profiles)]
        print(f"🚀 Running: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ AI faces generated successfully!")
            print("📁 Check ai_generated_faces/ for campaign images")
            return True
        else:
            print(f"❌ Generation failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def run_ai_demo():
    """Run AI face demo without API key"""
    print("🎭 Running AI face generation demo...")
    
    try:
        cmd = ['python', 'demo_ai_compositor.py']
        print(f"🚀 Running: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ AI demo completed successfully!")
            print("📁 Check test_images/output/ for demo campaign images")
            return True
        else:
            print(f"❌ Demo failed: {result.stderr}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def validate_system():
    """Run complete system validation"""
    print("🧪 Running complete system validation...")
    
    validation_scripts = [
        'final_validation.py',
        'demo_variations.py'
    ]
    
    success = True
    for script in validation_scripts:
        if Path(script).exists():
            try:
                cmd = ['python', script]
                print(f"🔬 Testing: {script}")
                result = subprocess.run(cmd, capture_output=True, text=True)
                
                if result.returncode == 0:
                    print(f"✅ {script} - PASSED")
                else:
                    print(f"❌ {script} - FAILED: {result.stderr}")
                    success = False
                    
            except Exception as e:
                print(f"❌ {script} - ERROR: {e}")
                success = False
        else:
            print(f"⚠️  {script} - NOT FOUND")
    
    if success:
        print("🎯 All validation tests PASSED!")
        print("🚀 System ready for production launch!")
    else:
        print("⚠️  Some validation tests failed")
    
    return success

def show_status():
    """Show current system status"""
    print("📊 CAMPAIGN SYSTEM STATUS")
    print("-" * 40)
    
    # Environment status
    env_status = "Virtual Env" if sys.prefix != sys.base_prefix else "System Python"
    print(f"🐍 Python Environment: {env_status}")
    
    # API key status  
    api_status = "Ready" if os.getenv('OPENAI_API_KEY') else "Demo Mode"
    print(f"🤖 AI Generation: {api_status}")
    
    # File counts
    output_dir = Path('../outputs/quality_tests/test_images/output')
    if output_dir.exists():
        image_count = len(list(output_dir.glob('*.png')))
        print(f"📁 Generated Images: {image_count}")
    
    ai_dir = Path('ai_generated_faces')
    if ai_dir.exists():
        ai_count = len(list(ai_dir.glob('*.png')))
        print(f"🤖 AI Campaign Images: {ai_count}")
    
    print("-" * 40)
    print("✨ Ready for anti-racism campaign launch!")

def main():
    parser = argparse.ArgumentParser(
        description="🎭 Beneath the Surface - Anti-Racism Campaign Launcher",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python launch_campaign.py user photo.jpg              # Process user photo
  python launch_campaign.py user photo.jpg --quality professional
  python launch_campaign.py ai --profiles 5             # Generate 5 AI faces
  python launch_campaign.py demo                        # Run AI demo
  python launch_campaign.py validate                    # Test system
  python launch_campaign.py status                      # Show status
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Campaign commands')
    
    # User photo processing
    user_parser = subparsers.add_parser('user', help='Process user photo')
    user_parser.add_argument('photo', help='Path to user photo')
    user_parser.add_argument('--quality', choices=['basic', 'enhanced', 'professional'], 
                           default='enhanced', help='Processing quality level')
    
    # AI face generation
    ai_parser = subparsers.add_parser('ai', help='Generate AI faces')
    ai_parser.add_argument('--profiles', type=int, default=3, 
                          help='Number of AI profiles to generate')
    
    # Demo mode
    subparsers.add_parser('demo', help='Run AI demo without API key')
    
    # Validation
    subparsers.add_parser('validate', help='Run system validation')
    
    # Status
    subparsers.add_parser('status', help='Show system status')
    
    args = parser.parse_args()
    
    print_banner()
    
    if not check_environment():
        print("❌ System check failed. Please fix issues above.")
        return 1
    
    if args.command == 'user':
        success = process_user_photo(args.photo, args.quality)
    elif args.command == 'ai':
        success = generate_ai_faces(args.profiles)
    elif args.command == 'demo':
        success = run_ai_demo()
    elif args.command == 'validate':
        success = validate_system()
    elif args.command == 'status':
        show_status()
        success = True
    else:
        parser.print_help()
        print("\n🎯 Quick start: python launch_campaign.py demo")
        success = True
    
    if success:
        print("\n🌟 Campaign mission accomplished!")
        print("💫 'Different faces, same foundation' - Take Part!")
        print("🤝 Supporting: Stand Up To Racism")
        return 0
    else:
        print("\n❌ Campaign launch encountered issues")
        return 1

if __name__ == '__main__':
    sys.exit(main())
