#!/usr/bin/env python3
"""
Test DALL-E Prompts for Face-Skeleton Campaign

Quick testing script to validate prompt effectiveness before full generation.
"""

import os
import sys
import argparse
from datetime import datetime
from pathlib import Path

import openai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class PromptTester:
    def __init__(self):
        """Initialize the prompt tester."""
        self.client = openai.OpenAI(api_key=os.getenv('OPENAI_API_KEY'))
        
        # Test prompts for each phase
        self.test_prompts = {
            "phase1_basic": "Professional portrait of young adult person with diverse features, solid black background, studio lighting, neutral expression, photorealistic quality",
            
            "phase1_enhanced": "Ultra-realistic professional portrait of young adult person with diverse features, solid black studio background, perfect lighting, neutral expression, commercial photography quality, centered composition, direct gaze, headshot photography",
            
            "phase2_basic": "Medical skull diagram, frontal view, white bones, black background, anatomical accuracy",
            
            "phase2_enhanced": "Medical anatomical illustration of human skull, frontal view, complete facial bones, white bone structure, black background, scientific diagram style, medical textbook accuracy, educational reference",
            
            "phase3_basic": "Split-face: left half human portrait, right half skull bones, vertical division, black background",
            
            "phase3_enhanced": "Split-face composition: left half photorealistic human portrait, right half anatomical skull bones, perfect vertical center division, seamless integration, medical illustration meets portrait photography, studio lighting, black background, educational anti-racism visual"
        }
        
        # Demographic variations for testing
        self.demographics = {
            "young_diverse": {
                "age_group": "young adult",
                "gender": "person",
                "ethnicity": "diverse features",
                "expression": "neutral expression"
            },
            "elderly_diverse": {
                "age_group": "elderly",
                "gender": "person", 
                "ethnicity": "distinguished features",
                "expression": "wise expression"
            },
            "middle_aged": {
                "age_group": "middle-aged",
                "gender": "person",
                "ethnicity": "professional appearance",
                "expression": "confident expression"
            }
        }
    
    def test_prompt(self, prompt: str, test_name: str = "test") -> bool:
        """Test a single prompt and return success status."""
        try:
            print(f"\n🧪 Testing: {test_name}")
            print(f"📝 Prompt: {prompt[:100]}{'...' if len(prompt) > 100 else ''}")
            
            # Use latest DALL-E 3 with optimal settings for campaign
            response = self.client.images.generate(
                model="dall-e-3",  # Latest model for best results
                prompt=prompt,
                size="1024x1024",
                quality="hd",      # HD quality for crisp details
                style="vivid",     # Vivid style for dramatic anti-racism visuals
                n=1
            )
            
            if response.data and len(response.data) > 0:
                print(f"✅ Success: Image generated")
                print(f"🔗 URL: {response.data[0].url}")
                return True
            else:
                print(f"❌ Failed: No image data returned")
                return False
                
        except Exception as e:
            print(f"❌ Failed: {str(e)}")
            return False
    
    def test_all_phases(self) -> dict:
        """Test all phase prompts and return results."""
        results = {}
        
        print("🚀 Testing all phase prompts...")
        
        for prompt_name, prompt in self.test_prompts.items():
            results[prompt_name] = self.test_prompt(prompt, prompt_name)
            
            # Add delay to respect rate limits
            import time
            time.sleep(2)
        
        return results
    
    def test_demographic_variations(self, base_prompt: str) -> dict:
        """Test prompt with different demographic variations."""
        results = {}
        
        print("🌍 Testing demographic variations...")
        
        for demo_name, demo_data in self.demographics.items():
            try:
                varied_prompt = base_prompt.format(**demo_data)
                results[demo_name] = self.test_prompt(varied_prompt, f"demo_{demo_name}")
                
                import time
                time.sleep(2)
                
            except Exception as e:
                print(f"❌ Failed to format prompt for {demo_name}: {str(e)}")
                results[demo_name] = False
        
        return results
    
    def validate_prompt_length(self, prompt: str) -> bool:
        """Validate prompt length is within DALL-E limits."""
        max_length = 4000  # DALL-E prompt limit
        
        if len(prompt) > max_length:
            print(f"⚠️  Warning: Prompt too long ({len(prompt)} chars, max {max_length})")
            return False
        else:
            print(f"✅ Prompt length OK ({len(prompt)} chars)")
            return True
    
    def suggest_improvements(self, prompt: str) -> list:
        """Suggest improvements for prompt quality."""
        suggestions = []
        
        # Check for key quality indicators
        quality_keywords = ["professional", "high-resolution", "quality", "realistic"]
        if not any(keyword in prompt.lower() for keyword in quality_keywords):
            suggestions.append("Add quality indicators (professional, high-resolution, etc.)")
        
        # Check for background specification
        if "background" not in prompt.lower():
            suggestions.append("Specify background (black background recommended)")
        
        # Check for lighting specification
        if "lighting" not in prompt.lower():
            suggestions.append("Add lighting specification (studio lighting, professional lighting)")
        
        # Check for composition details
        composition_keywords = ["centered", "composition", "framing"]
        if not any(keyword in prompt.lower() for keyword in composition_keywords):
            suggestions.append("Add composition details (centered, professional framing)")
        
        return suggestions

def main():
    """Main function for prompt testing."""
    parser = argparse.ArgumentParser(description="Test DALL-E prompts for face-skeleton campaign")
    
    parser.add_argument("--phase", type=int, choices=[1, 2, 3],
                       help="Test specific phase prompts")
    parser.add_argument("--prompt", type=str,
                       help="Test custom prompt")
    parser.add_argument("--demographics", action="store_true",
                       help="Test demographic variations")
    parser.add_argument("--all", action="store_true",
                       help="Test all predefined prompts")
    parser.add_argument("--validate", type=str,
                       help="Validate and analyze specific prompt")
    
    args = parser.parse_args()
    
    # Validate API key
    if not os.getenv('OPENAI_API_KEY'):
        print("❌ Error: OPENAI_API_KEY not found in environment")
        print("Please create a .env file with your OpenAI API key")
        sys.exit(1)
    
    tester = PromptTester()
    
    try:
        if args.validate:
            # Validate prompt
            print(f"🔍 Analyzing prompt: {args.validate}")
            is_valid_length = tester.validate_prompt_length(args.validate)
            suggestions = tester.suggest_improvements(args.validate)
            
            if suggestions:
                print("\n💡 Suggestions for improvement:")
                for suggestion in suggestions:
                    print(f"  • {suggestion}")
            else:
                print("✅ Prompt looks good!")
        
        elif args.prompt:
            # Test custom prompt
            success = tester.test_prompt(args.prompt, "custom")
            if success:
                print("🎉 Custom prompt test successful!")
            else:
                print("💥 Custom prompt test failed!")
        
        elif args.phase:
            # Test specific phase
            if args.phase == 1:
                prompts_to_test = {k: v for k, v in tester.test_prompts.items() if "phase1" in k}
            elif args.phase == 2:
                prompts_to_test = {k: v for k, v in tester.test_prompts.items() if "phase2" in k}
            elif args.phase == 3:
                prompts_to_test = {k: v for k, v in tester.test_prompts.items() if "phase3" in k}
            
            results = {}
            for name, prompt in prompts_to_test.items():
                results[name] = tester.test_prompt(prompt, name)
                import time
                time.sleep(2)
            
            # Print summary
            print(f"\n📊 Phase {args.phase} Test Results:")
            for name, success in results.items():
                status = "✅ PASS" if success else "❌ FAIL"
                print(f"  {name}: {status}")
        
        elif args.demographics:
            # Test demographic variations
            base_prompt = "Professional portrait of {age_group} {gender} with {ethnicity}, solid black background, studio lighting, {expression}, photorealistic quality"
            results = tester.test_demographic_variations(base_prompt)
            
            print("\n📊 Demographic Variation Results:")
            for demo, success in results.items():
                status = "✅ PASS" if success else "❌ FAIL"
                print(f"  {demo}: {status}")
        
        elif args.all:
            # Test all prompts
            results = tester.test_all_phases()
            
            print("\n📊 All Prompts Test Results:")
            passed = sum(1 for success in results.values() if success)
            total = len(results)
            
            for name, success in results.items():
                status = "✅ PASS" if success else "❌ FAIL"
                print(f"  {name}: {status}")
            
            print(f"\n🎯 Overall: {passed}/{total} prompts passed ({passed/total*100:.1f}%)")
        
        else:
            # Default: quick test of basic prompts
            print("🚀 Running quick test of basic prompts...")
            
            basic_prompts = {
                "phase1": tester.test_prompts["phase1_basic"],
                "phase2": tester.test_prompts["phase2_basic"],  
                "phase3": tester.test_prompts["phase3_basic"]
            }
            
            results = {}
            for name, prompt in basic_prompts.items():
                results[name] = tester.test_prompt(prompt, name)
                import time
                time.sleep(2)
            
            print(f"\n📊 Quick Test Results:")
            for name, success in results.items():
                status = "✅ PASS" if success else "❌ FAIL"
                print(f"  {name}: {status}")
    
    except Exception as e:
        print(f"💥 Testing failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
