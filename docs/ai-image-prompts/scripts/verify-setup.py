#!/usr/bin/env python3
"""
Quick setup verification script for the Face-Skeleton AI generation system.

This script verifies:
1. Python environment is properly configured
2. All required packages are installed
3. OpenAI API connectivity (if API key provided)
4. File structure is correct
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible."""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8+ required")
        return False
    print(f"✅ Python {version.major}.{version.minor}.{version.micro}")
    return True

def check_packages():
    """Check if all required packages are installed."""
    package_imports = {
        'openai': 'openai',
        'python-dotenv': 'dotenv',
        'Pillow': 'PIL',
        'requests': 'requests',
        'pytest': 'pytest',
        'black': 'black',
        'flake8': 'flake8',
        'numpy': 'numpy',
        'pandas': 'pandas'
    }
    
    missing = []
    for package_name, import_name in package_imports.items():
        try:
            __import__(import_name)
            print(f"✅ {package_name}")
        except ImportError:
            print(f"❌ {package_name}")
            missing.append(package_name)
    
    if missing:
        print(f"\nMissing packages: {', '.join(missing)}")
        print("Run: pip install -r requirements.txt")
        return False
    
    return True

def check_file_structure():
    """Check if all required files and directories exist."""
    required_files = [
        'requirements.txt',
        'generate-face-skeleton.py',
        'test-prompts.py',
        '.env.example',
        '.gitignore'
    ]
    
    required_dirs = [
        '../output',
        '../test-results',
        '../prompt-templates'
    ]
    
    all_good = True
    
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file}")
            all_good = False
    
    for dir_path in required_dirs:
        if Path(dir_path).exists():
            print(f"✅ {dir_path}/")
        else:
            print(f"❌ {dir_path}/")
            all_good = False
    
    return all_good

def check_env_setup():
    """Check environment configuration."""
    from dotenv import load_dotenv
    
    # Try to load .env file
    if Path('.env').exists():
        load_dotenv()
        print("✅ .env file found")
        
        # Check for API key
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key and api_key != 'your_openai_api_key_here':
            print("✅ OpenAI API key configured")
            return True
        else:
            print("⚠️  OpenAI API key not configured")
            print("   Copy .env.example to .env and add your API key")
            return False
    else:
        print("⚠️  .env file not found")
        print("   Copy .env.example to .env and configure")
        return False

def test_openai_connection():
    """Test OpenAI API connection if configured."""
    try:
        from openai import OpenAI
        from dotenv import load_dotenv
        
        load_dotenv()
        api_key = os.getenv('OPENAI_API_KEY')
        org_id = os.getenv('OPENAI_ORG_ID')
        
        if not api_key or api_key == 'your_openai_api_key_here':
            print("⚠️  Skipping OpenAI connection test (no API key)")
            return True
        
        # Create client with or without organization ID
        if org_id and org_id.strip():
            client = OpenAI(api_key=api_key, organization=org_id)
        else:
            client = OpenAI(api_key=api_key)
        
        # Test with a simple completion
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Test"}],
            max_tokens=1
        )
        
        print("✅ OpenAI API connection successful")
        return True
        
    except Exception as e:
        print(f"❌ OpenAI API connection failed: {e}")
        return False

def main():
    """Run all verification checks."""
    print("🔬 Face-Skeleton AI Generation Setup Verification")
    print("=" * 50)
    
    checks = [
        ("Python Version", check_python_version),
        ("Required Packages", check_packages),
        ("File Structure", check_file_structure),
        ("Environment Setup", check_env_setup),
        ("OpenAI Connection", test_openai_connection)
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n📋 {name}:")
        result = check_func()
        results.append((name, result))
    
    print("\n" + "=" * 50)
    print("📊 Summary:")
    
    all_passed = True
    for name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"   {name}: {status}")
        if not result:
            all_passed = False
    
    if all_passed:
        print("\n🎉 All checks passed! Ready to generate AI images.")
        print("\n🚀 Next steps:")
        print("   1. Configure .env file with your OpenAI API key")
        print("   2. Run: python test-prompts.py")
        print("   3. Check ../output/ for generated images")
    else:
        print("\n⚠️  Some checks failed. Please resolve issues above.")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
