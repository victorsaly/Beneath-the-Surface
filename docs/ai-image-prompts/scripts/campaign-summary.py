#!/usr/bin/env python3
"""
Campaign Results Summary - Compare all generated versions
Shows all campaign generation attempts and their focus areas.
"""

import os
from pathlib import Path
import json

def summarize_campaign_results():
    """Show summary of all generated campaign images."""
    
    faces_dir = Path("../faces")
    
    print("🎭 'Beneath the Surface' Campaign Generation Summary")
    print("=" * 60)
    print("Comparing all generated versions for resemblance accuracy\n")
    
    if not faces_dir.exists():
        print("❌ No faces directory found")
        return
    
    sessions = []
    
    # Find all session directories
    for item in faces_dir.iterdir():
        if item.is_dir():
            sessions.append(item)
    
    if not sessions:
        print("❌ No generation sessions found")
        return
    
    print(f"📊 Found {len(sessions)} generation sessions:\n")
    
    # Analyze each session
    for i, session_dir in enumerate(sorted(sessions), 1):
        session_name = session_dir.name
        
        print(f"## {i}. {session_name}")
        print("=" * 40)
        
        # Check for generated images
        generated_dir = session_dir / "generated"
        if generated_dir.exists():
            images = list(generated_dir.glob("*.png"))
            print(f"📸 Generated Images: {len(images)}")
            
            for img in images:
                print(f"   • {img.name}")
        
        # Check for source image
        source_dir = session_dir / "source"
        if source_dir.exists():
            sources = list(source_dir.glob("*"))
            if sources:
                print(f"📁 Source Image: {sources[0].name}")
        
        # Check for review file
        review_files = list(session_dir.glob("*REVIEW.md"))
        if review_files:
            print(f"📋 Review: {review_files[0].name}")
        
        # Check metadata for focus type
        metadata_dir = session_dir / "metadata"
        if metadata_dir.exists():
            metadata_files = list(metadata_dir.glob("*.json"))
            if metadata_files:
                try:
                    with open(metadata_files[0], 'r') as f:
                        metadata = json.load(f)
                        if 'realism_focus' in metadata:
                            print(f"🎯 Focus: {metadata['realism_focus']}")
                        elif 'target_features' in metadata:
                            print("🎯 Focus: Maximum resemblance")
                        else:
                            print("🎯 Focus: Standard generation")
                except:
                    pass
        
        print()
    
    print("🔍 RESEMBLANCE COMPARISON GUIDE")
    print("=" * 40)
    print("""
To evaluate which version looks most like you:

1. **Open each generated folder**
2. **Compare phase1_* images with your source photo**
3. **Look for these key matches:**
   • Face shape and jawline
   • Eye color and expression  
   • Hair color and style
   • Skin tone accuracy
   • Facial hair representation
   • Overall recognizability

4. **Best version criteria:**
   • You can recognize yourself immediately
   • Friends/family would identify you
   • Maintains your distinctive features
   • Professional photo quality

5. **Campaign effectiveness:**
   • Personal connection to the image
   • Powerful "that's me" impact
   • Social sharing potential
   • Anti-racism message resonance
""")
    
    print("\n🎯 CAMPAIGN MESSAGE IMPACT")
    print("=" * 40)
    print("""
When the generated image looks exactly like you:
• **Personal Impact**: "This is literally me beneath the surface"
• **Universal Truth**: All humans share the same skeletal foundation  
• **Anti-Racism Power**: Visual proof of human equality
• **Social Change**: Personal stake in fighting prejudice

The more realistic the resemblance, the more powerful the campaign message becomes.
""")
    
    print("📁 SESSION DIRECTORIES:")
    for session in sorted(sessions):
        print(f"   {session}")
    
    print(f"\n✨ Review your images and select the most realistic version!")
    print(f"🎨 'Different faces, same foundation' - Now personalized for you!")

if __name__ == "__main__":
    summarize_campaign_results()
