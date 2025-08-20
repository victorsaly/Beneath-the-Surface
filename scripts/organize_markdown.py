#!/usr/bin/env python3
"""
📄 Markdown Organizer - Clean up root directory
Goal: Keep only README.md in root, move others to appropriate locations
"""

import os
import shutil
from pathlib import Path
import time

class MarkdownOrganizer:
    def __init__(self):
        self.root_dir = Path(".")
        self.timestamp = int(time.time())
        
        # Files that should STAY in root
        self.keep_in_root = {
            "README.md"  # Main project overview - stays in root
        }
        
        # Categorization mapping
        self.categories = {
            # Setup and Installation Guides -> docs/development/
            "QUICK_START_GUIDE.md": "docs/development/quick-start-guide.md",
            "QUICK_START.md": "docs/development/quick-start.md", 
            "SETUP_COMPLETE.md": "docs/development/setup-complete.md",
            "CREDIT_SETUP.md": "docs/development/credit-setup.md",
            "REPLICATE_SETUP_GUIDE.md": "docs/development/replicate-setup-guide.md",
            "AUTOMATIC1111_SETUP.md": "docs/development/automatic1111-setup.md",
            
            # Implementation Status Reports -> docs/development/
            "IMPLEMENTATION_COMPLETE.md": "docs/development/implementation-complete.md",
            "AI_INTEGRATION_COMPLETE.md": "docs/development/ai-integration-complete.md",
            "CAMPAIGN_COMPLETE.md": "docs/development/campaign-complete.md",
            
            # Technical Analysis -> docs/development/
            "QUALITY_COMPARISON.md": "docs/development/quality-comparison.md",
            "REALISTIC_AI_APPROACHES.md": "docs/development/realistic-ai-approaches.md",
        }
        
        print("📄 Markdown Organizer")
        print("🎯 Keep only README.md in root")
    
    def analyze_markdown_files(self):
        """Analyze current markdown files in root"""
        
        print(f"\n📊 ANALYZING MARKDOWN FILES IN ROOT")
        print("-" * 50)
        
        md_files = [f for f in self.root_dir.iterdir() 
                   if f.is_file() and f.suffix == '.md']
        
        keep_files = []
        move_files = []
        
        for md_file in md_files:
            if md_file.name in self.keep_in_root:
                keep_files.append(md_file.name)
                print(f"   ✅ KEEP: {md_file.name} (main project overview)")
            elif md_file.name in self.categories:
                new_location = self.categories[md_file.name]
                move_files.append((md_file.name, new_location))
                print(f"   📁 MOVE: {md_file.name} -> {new_location}")
            else:
                # Default: move to docs/development/
                new_name = md_file.name.lower().replace('_', '-')
                new_location = f"docs/development/{new_name}"
                move_files.append((md_file.name, new_location))
                print(f"   📁 MOVE: {md_file.name} -> {new_location} (default)")
        
        print(f"\n📈 SUMMARY:")
        print(f"   ✅ Keep in root: {len(keep_files)} files")
        print(f"   📁 Move to docs: {len(move_files)} files")
        
        return keep_files, move_files
    
    def move_markdown_files(self, move_files):
        """Move markdown files to their proper locations"""
        
        print(f"\n📁 MOVING MARKDOWN FILES")
        print("-" * 50)
        
        moved_count = 0
        
        for current_name, new_location in move_files:
            current_path = self.root_dir / current_name
            new_path = self.root_dir / new_location
            
            try:
                # Create directory if needed
                new_path.parent.mkdir(parents=True, exist_ok=True)
                
                # Backup if file exists
                if new_path.exists():
                    backup_path = new_path.parent / f"{new_path.stem}_backup_{self.timestamp}.md"
                    shutil.move(str(new_path), str(backup_path))
                    print(f"   💾 Backed up existing: {new_path.name}")
                
                # Move file
                shutil.move(str(current_path), str(new_path))
                print(f"   ✅ Moved: {current_name} -> {new_location}")
                moved_count += 1
                
            except Exception as e:
                print(f"   ❌ Error moving {current_name}: {e}")
        
        print(f"✅ Moved {moved_count} markdown files")
    
    def verify_root_cleanup(self):
        """Verify only README.md remains in root"""
        
        print(f"\n🔍 VERIFYING ROOT CLEANUP")
        print("-" * 50)
        
        md_files = [f for f in self.root_dir.iterdir() 
                   if f.is_file() and f.suffix == '.md']
        
        print(f"📄 Markdown files remaining in root:")
        for md_file in md_files:
            if md_file.name == "README.md":
                print(f"   ✅ {md_file.name} (correct - main project overview)")
            else:
                print(f"   ⚠️  {md_file.name} (should be moved)")
        
        if len(md_files) == 1 and md_files[0].name == "README.md":
            print(f"\n🎯 SUCCESS: Only README.md remains in root!")
            return True
        else:
            print(f"\n⚠️  Root still contains {len(md_files)} markdown files")
            return False
    
    def organize_markdown(self):
        """Main organization function"""
        
        print("📄" + "="*60 + "📄")
        print("📝     MARKDOWN FILE ORGANIZER     📝")
        print("🎯     Keep Only README.md in Root     🎯")
        print("📄" + "="*60 + "📄")
        
        # Step 1: Analyze current files
        keep_files, move_files = self.analyze_markdown_files()
        
        # Step 2: Move files to proper locations
        if move_files:
            self.move_markdown_files(move_files)
        else:
            print("\n✅ No files need to be moved!")
        
        # Step 3: Verify cleanup
        success = self.verify_root_cleanup()
        
        # Step 4: Show final status
        print(f"\n🌟 MARKDOWN ORGANIZATION COMPLETE!")
        if success:
            print("✅ Root directory is clean - only README.md remains")
            print("✅ All other markdown files moved to docs/development/")
            print("✅ Professional project structure maintained")
        else:
            print("⚠️  Some files may need manual review")
        
        return success

def main():
    """Main function"""
    
    organizer = MarkdownOrganizer()
    
    if len(os.sys.argv) > 1:
        command = os.sys.argv[1].lower()
        
        if command == "organize":
            success = organizer.organize_markdown()
            if success:
                print(f"\n🎉 Markdown organization successful!")
            else:
                print(f"\n⚠️  Please review remaining files manually")
                
        elif command == "preview":
            organizer.analyze_markdown_files()
            print("\n📋 Preview complete - run 'organize' to apply changes")
            
        else:
            print("❌ Unknown command")
    else:
        print("📄 Markdown File Organizer")
        print("🎯 Clean up root directory")
        print()
        print("Commands:")
        print("  python organize_markdown.py organize  # Move files to proper locations")
        print("  python organize_markdown.py preview   # Preview what will be moved")
        print()
        print("✅ Keeps only README.md in root for professional structure")

if __name__ == "__main__":
    main()
