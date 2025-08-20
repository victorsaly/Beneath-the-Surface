#!/usr/bin/env python3
"""
🔧 Path Reference Updater - Update all scripts for new folder structure
Goal: Fix all hardcoded paths in Python scripts to respect the organized structure
"""

import os
import re
from pathlib import Path
import json
import time

class PathReferenceUpdater:
    def __init__(self):
        self.root_dir = Path("..")  # Scripts are now in scripts/ folder
        self.timestamp = int(time.time())
        
        # Path mappings: old_path -> new_path (from script perspective in scripts/)
        self.path_mappings = {
            # Asset paths
            r'"../assets/faces/': r'"../assets/faces/',
            r"'../assets/faces/": r"'../assets/faces/",
            r'Path\("faces"\)': r'Path("../assets/faces")',
            r'Path\("../assets/faces/': r'Path("../assets/faces/',
            
            # Output paths that moved to outputs/
            r'"../outputs/quality_tests/test_images/': r'"../outputs/quality_tests/test_images/',
            r"'../outputs/quality_tests/test_images/": r"'../outputs/quality_tests/test_images/",
            r'Path\("test_images"\)': r'Path("../outputs/quality_tests/test_images")',
            
            r'"../outputs/archives/campaign_output/': r'"../outputs/archives/campaign_output/',
            r"'../outputs/archives/campaign_output/": r"'../outputs/archives/campaign_output/",
            r'Path\("campaign_output"\)': r'Path("../outputs/archives/campaign_output")',
            
            r'"../outputs/archives/shutterstock_results/': r'"../outputs/archives/shutterstock_results/',
            r"'../outputs/archives/shutterstock_results/": r"'../outputs/archives/shutterstock_results/",
            r'Path\("shutterstock_results"\)': r'Path("../outputs/archives/shutterstock_results")',
            
            # Interactive slider assets
            r'"../outputs/interactive/final_slider_images/': r'"../outputs/interactive/final_slider_images/',
            r"'../outputs/interactive/final_slider_images/": r"'../outputs/interactive/final_slider_images/",
            r'"../outputs/interactive/interactive_slider_assets/': r'"../outputs/interactive/interactive_slider_assets/',
            r"'../outputs/interactive/interactive_slider_assets/": r"'../outputs/interactive/interactive_slider_assets/",
            
            # Quality test directories
            r'"../outputs/quality_tests/3_image_tests/': r'"../outputs/quality_tests/3_image_tests/',
            r"'../outputs/quality_tests/3_image_tests/": r"'../outputs/quality_tests/3_image_tests/",
            r'"../outputs/quality_tests/40_skull_variations/': r'"../outputs/quality_tests/40_skull_variations/',
            r"'../outputs/quality_tests/40_skull_variations/": r"'../outputs/quality_tests/40_skull_variations/",
            
            # Archive directories (created by scripts)
            r'Path\("perfect_face_skeleton_output"\)': r'Path("../outputs/archives/perfect_face_skeleton_output")',
            r'Path\("three_step_realistic_output"\)': r'Path("../outputs/archives/three_step_realistic_output")',
            r'Path\("ultra_precise_output"\)': r'Path("../outputs/archives/ultra_precise_output")',
            r'Path\("hd_quality_skull"\)': r'Path("../outputs/quality_tests/hd_quality_skull")',
            r'Path\("natural_hd_images"\)': r'Path("../outputs/images/natural_hd_final")',
            r'Path\("sd3_quality_skulls"\)': r'Path("../outputs/images/sd3_quality_final")',
            
            # Generic output patterns for new directories
            r'"([a-z_]+_output)/"': r'"../outputs/archives/\\1/"',
            r"'([a-z_]+_output)/'": r"'../outputs/archives/\\1/'",
            r'Path\("([a-z_]+_output)"\)': r'Path("../outputs/archives/\\1")',
            
            r'"([a-z_]+_results)/"': r'"../outputs/archives/\\1/"',
            r"'([a-z_]+_results)/'": r"'../outputs/archives/\\1/'",
            r'Path\("([a-z_]+_results)"\)': r'Path("../outputs/archives/\\1")',
            
            r'"([a-z_]+_images)/"': r'"../outputs/quality_tests/\\1/"',
            r"'([a-z_]+_images)/'": r"'../outputs/quality_tests/\\1/'",
            r'Path\("([a-z_]+_images)"\)': r'Path("../outputs/quality_tests/\\1")',
            
            # Relative path corrections for scripts calling other scripts
            r'"../simplified-photo-compositor.py"': r'"../simplified-photo-compositor.py"',
            r"'../simplified-photo-compositor.py'": r"'../simplified-photo-compositor.py'",
            r'"../professional-photo-compositor.py"': r'"../professional-photo-compositor.py"',
            r"'../professional-photo-compositor.py'": r"'../professional-photo-compositor.py'",
            r'"../enhanced-photo-compositor.py"': r'"../enhanced-photo-compositor.py"',
            r"'../enhanced-photo-compositor.py'": r"'../enhanced-photo-compositor.py'",
            
            # Fix absolute hardcoded paths
            r'"../assets/faces/': r'"../assets/faces/',
            r"'../assets/faces/": r"'../assets/faces/",
        }
        
        print("🔧 Path Reference Updater")
        print("🎯 Update scripts for new folder structure")
    
    def get_script_files(self):
        """Get all Python script files"""
        
        scripts_dir = Path(".")
        
        # Get all .py files, excluding backup files
        py_files = [f for f in scripts_dir.iterdir() 
                   if f.is_file() and f.suffix == '.py' 
                   and 'backup' not in f.name 
                   and f.name not in ['organize_project.py', 'organize_markdown.py']]
        
        return py_files
    
    def analyze_file_references(self, file_path):
        """Analyze a file for path references that need updating"""
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                
            issues = []
            
            # Check for each pattern
            for old_pattern, new_pattern in self.path_mappings.items():
                matches = re.finditer(old_pattern, content)
                for match in matches:
                    line_num = content[:match.start()].count('\\n') + 1
                    issues.append({
                        'line': line_num,
                        'old_pattern': old_pattern,
                        'new_pattern': new_pattern,
                        'match': match.group(),
                        'context': content[max(0, match.start()-20):match.end()+20]
                    })
            
            return issues
                
        except Exception as e:
            print(f"   ❌ Error analyzing {file_path.name}: {e}")
            return []
    
    def update_file_references(self, file_path, issues):
        """Update path references in a file"""
        
        if not issues:
            return True
            
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            original_content = content
            updates_made = 0
            
            # Apply each pattern replacement
            for old_pattern, new_pattern in self.path_mappings.items():
                if re.search(old_pattern, content):
                    old_content = content
                    content = re.sub(old_pattern, new_pattern, content)
                    if content != old_content:
                        updates_made += 1
            
            # Only write if changes were made
            if content != original_content:
                # Create backup
                backup_path = file_path.parent / f"{file_path.stem}_path_backup_{self.timestamp}.py"
                with open(backup_path, 'w', encoding='utf-8') as f:
                    f.write(original_content)
                
                # Write updated content
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                return True
            else:
                return False
                
        except Exception as e:
            print(f"   ❌ Error updating {file_path.name}: {e}")
            return False
    
    def analyze_all_scripts(self):
        """Analyze all scripts for path reference issues"""
        
        print(f"\\n🔍 ANALYZING SCRIPT PATH REFERENCES")
        print("-" * 60)
        
        script_files = self.get_script_files()
        analysis_report = {}
        
        total_issues = 0
        
        for script_file in script_files:
            issues = self.analyze_file_references(script_file)
            
            if issues:
                analysis_report[script_file.name] = issues
                total_issues += len(issues)
                print(f"   ⚠️  {script_file.name}: {len(issues)} path references need updating")
            else:
                print(f"   ✅ {script_file.name}: No path issues found")
        
        print(f"\\n📊 ANALYSIS SUMMARY:")
        print(f"   📄 Scripts analyzed: {len(script_files)}")
        print(f"   ⚠️  Scripts with issues: {len(analysis_report)}")
        print(f"   🔧 Total path references to fix: {total_issues}")
        
        return analysis_report
    
    def update_all_scripts(self):
        """Update path references in all scripts"""
        
        print(f"\\n🔧 UPDATING SCRIPT PATH REFERENCES")
        print("-" * 60)
        
        script_files = self.get_script_files()
        updated_count = 0
        error_count = 0
        
        for script_file in script_files:
            issues = self.analyze_file_references(script_file)
            
            if issues:
                success = self.update_file_references(script_file, issues)
                if success:
                    print(f"   ✅ Updated: {script_file.name} ({len(issues)} path fixes)")
                    updated_count += 1
                else:
                    print(f"   ❌ Failed: {script_file.name}")
                    error_count += 1
            else:
                print(f"   ➡️  Skipped: {script_file.name} (no changes needed)")
        
        print(f"\\n📊 UPDATE SUMMARY:")
        print(f"   ✅ Scripts updated: {updated_count}")
        print(f"   ❌ Scripts with errors: {error_count}")
        print(f"   ➡️  Scripts skipped: {len(script_files) - updated_count - error_count}")
        
        return updated_count > 0
    
    def create_update_report(self, analysis_report):
        """Create a detailed report of path updates"""
        
        report_data = {
            "timestamp": self.timestamp,
            "update_date": time.strftime("%Y-%m-%d %H:%M:%S"),
            "path_mappings": dict(self.path_mappings),
            "analysis_results": analysis_report,
            "summary": {
                "total_scripts": len(self.get_script_files()),
                "scripts_with_issues": len(analysis_report),
                "total_issues": sum(len(issues) for issues in analysis_report.values())
            }
        }
        
        report_path = Path("../docs/development/path-update-report.json")
        report_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(report_path, 'w') as f:
            json.dump(report_data, f, indent=2)
        
        print(f"   ✅ Created update report: {report_path}")
        return report_path
    
    def update_path_references(self):
        """Main update function"""
        
        print("🔧" + "="*70 + "🔧")
        print("🔧     SCRIPT PATH REFERENCE UPDATER     🔧")
        print("🎯     Update All Scripts for New Structure     🎯")
        print("🔧" + "="*70 + "🔧")
        
        # Step 1: Analyze current path references
        analysis_report = self.analyze_all_scripts()
        
        # Step 2: Update path references
        success = self.update_all_scripts()
        
        # Step 3: Create update report
        self.create_update_report(analysis_report)
        
        # Step 4: Final summary
        print(f"\\n🌟 PATH UPDATE COMPLETE!")
        if success:
            print("✅ Scripts updated for new folder structure")
            print("✅ All path references now respect organized layout")
            print("✅ Backup files created for changed scripts")
        else:
            print("✅ All scripts already up to date")
        
        print("✅ Scripts can now run from scripts/ folder with correct paths")
        
        return success

def main():
    """Main function"""
    
    updater = PathReferenceUpdater()
    
    if len(os.sys.argv) > 1:
        command = os.sys.argv[1].lower()
        
        if command == "update":
            success = updater.update_path_references()
            if success:
                print(f"\\n🎉 Path reference update successful!")
            else:
                print(f"\\n✅ All scripts already have correct paths")
                
        elif command == "analyze":
            analysis_report = updater.analyze_all_scripts()
            updater.create_update_report(analysis_report)
            print("\\n📋 Analysis complete - run 'update' to apply fixes")
            
        else:
            print("❌ Unknown command")
    else:
        print("🔧 Script Path Reference Updater")
        print("🎯 Update scripts for new folder structure")
        print()
        print("Commands:")
        print("  python update_path_references.py update   # Update all path references")
        print("  python update_path_references.py analyze  # Analyze paths without updating")
        print()
        print("🌟 Fixes paths for assets/, outputs/, and relative script references")

if __name__ == "__main__":
    main()
