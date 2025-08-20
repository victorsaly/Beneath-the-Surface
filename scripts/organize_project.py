#!/usr/bin/env python3
"""
🧹 Project Organizer - Clean up FaceCampaign structure
Goal: Organize all outputs, scripts, and data into proper folder structure
"""

import os
import shutil
from pathlib import Path
import json
import time

class ProjectOrganizer:
    def __init__(self):
        self.root_dir = Path(".")
        self.timestamp = int(time.time())
        
        # Define the new organized structure
        self.structure = {
            "scripts/": {
                "description": "All Python processing scripts",
                "patterns": ["*.py"],
                "exclude": ["organize_project.py", "__pycache__"]
            },
            "outputs/": {
                "description": "All generated campaign outputs",
                "subdirs": {
                    "images/": "Final campaign images",
                    "interactive/": "HTML sliders and interactive demos", 
                    "quality_tests/": "Quality comparison and test outputs",
                    "archives/": "Historical outputs and experiments"
                }
            },
            "assets/": {
                "description": "Source images and reference materials",
                "subdirs": {
                    "faces/": "Source face images",
                    "references/": "Reference images and inspiration"
                }
            },
            "docs/": {
                "description": "Documentation and instructions",
                "subdirs": {
                    "instructions/": "Copilot instructions and guidelines",
                    "development/": "Development logs and progress",
                    "legal/": "Legal and licensing information"
                }
            },
            "environment/": {
                "description": "Virtual environments and dependencies",
                "patterns": ["*-env/", "venv/", ".venv/"]
            }
        }
        
        print("🧹 FaceCampaign Project Organizer")
        print("🎯 Creating clean, professional structure")
    
    def create_directory_structure(self):
        """Create the organized directory structure"""
        
        print(f"\n📁 CREATING ORGANIZED STRUCTURE")
        print("-" * 40)
        
        for main_dir, config in self.structure.items():
            main_path = self.root_dir / main_dir
            main_path.mkdir(exist_ok=True)
            
            print(f"📂 {main_dir:<20} - {config['description']}")
            
            # Create subdirectories if defined
            if "subdirs" in config:
                for subdir, desc in config["subdirs"].items():
                    sub_path = main_path / subdir
                    sub_path.mkdir(exist_ok=True)
                    print(f"   📁 {subdir:<15} - {desc}")
        
        print("✅ Directory structure created")
    
    def organize_scripts(self):
        """Move all Python scripts to scripts/ folder"""
        
        print(f"\n🐍 ORGANIZING PYTHON SCRIPTS")
        print("-" * 40)
        
        scripts_dir = self.root_dir / "scripts"
        scripts_dir.mkdir(exist_ok=True)
        
        moved_count = 0
        
        # Get ALL Python files in root (not just *.py pattern)
        all_py_files = [f for f in self.root_dir.iterdir() 
                       if f.is_file() and f.suffix == '.py' and f.name != 'organize_project.py']
        
        for py_file in all_py_files:
            dest_path = scripts_dir / py_file.name
            
            try:
                if dest_path.exists():
                    # Create backup if file exists
                    backup_path = scripts_dir / f"{py_file.stem}_backup_{self.timestamp}.py"
                    shutil.move(str(dest_path), str(backup_path))
                    print(f"   💾 Backed up existing: {dest_path.name}")
                
                shutil.move(str(py_file), str(dest_path))
                print(f"   ✅ Moved: {py_file.name}")
                moved_count += 1
                
            except Exception as e:
                print(f"   ❌ Error moving {py_file.name}: {e}")
        
        print(f"✅ Moved {moved_count} Python scripts")
    
    def organize_outputs(self):
        """Organize all output directories and files"""
        
        print(f"\n📊 ORGANIZING OUTPUTS")
        print("-" * 40)
        
        outputs_dir = self.root_dir / "outputs"
        images_dir = outputs_dir / "images"
        interactive_dir = outputs_dir / "interactive"
        quality_dir = outputs_dir / "quality_tests"
        archives_dir = outputs_dir / "archives"
        
        # Get ALL directories in root (except the ones we created)
        exclude_dirs = {"scripts", "outputs", "assets", "docs", "environment", ".github", ".git"}
        
        # Find all directories that need to be moved
        all_root_dirs = [d for d in self.root_dir.iterdir() 
                        if d.is_dir() and d.name not in exclude_dirs]
        
        # Mapping of current directories to new locations
        directory_mappings = {}
        
        # Categorize directories based on their names
        for dir_path in all_root_dirs:
            dir_name = dir_path.name
            
            # Campaign and output directories -> archives
            if any(keyword in dir_name.lower() for keyword in 
                   ["campaign", "output", "results", "generated", "shutterstock"]):
                directory_mappings[dir_name] = archives_dir / dir_name
            
            # Test and quality directories -> quality_tests
            elif any(keyword in dir_name.lower() for keyword in 
                     ["test", "quality", "enhanced", "variations", "alignment"]):
                directory_mappings[dir_name] = quality_dir / dir_name
            
            # Slider and interactive assets -> interactive
            elif any(keyword in dir_name.lower() for keyword in 
                     ["slider", "interactive"]):
                directory_mappings[dir_name] = interactive_dir / dir_name
            
            # Model and technique experiments -> archives
            elif any(keyword in dir_name.lower() for keyword in 
                     ["model", "blending", "skull", "face", "medical", "realistic", "futuristic"]):
                directory_mappings[dir_name] = archives_dir / dir_name
            
            # Everything else -> archives (safer to keep than delete)
            else:
                directory_mappings[dir_name] = archives_dir / dir_name
        
        moved_dirs = 0
        
        for current_dir, new_location in directory_mappings.items():
            current_path = self.root_dir / current_dir
            
            if current_path.exists() and current_path.is_dir():
                try:
                    new_location.parent.mkdir(parents=True, exist_ok=True)
                    
                    if new_location.exists():
                        # Backup existing
                        backup_path = new_location.parent / f"{new_location.name}_backup_{self.timestamp}"
                        shutil.move(str(new_location), str(backup_path))
                        print(f"   💾 Backed up: {new_location.name}")
                    
                    shutil.move(str(current_path), str(new_location))
                    print(f"   ✅ Moved: {current_dir} -> {new_location.relative_to(self.root_dir)}")
                    moved_dirs += 1
                    
                except Exception as e:
                    print(f"   ❌ Error moving {current_dir}: {e}")
        
        # Move HTML files to interactive
        html_files = [f for f in self.root_dir.iterdir() 
                     if f.is_file() and f.suffix == '.html']
        for html_file in html_files:
            try:
                dest_path = interactive_dir / html_file.name
                if dest_path.exists():
                    backup_path = interactive_dir / f"{html_file.stem}_backup_{self.timestamp}.html"
                    shutil.move(str(dest_path), str(backup_path))
                
                shutil.move(str(html_file), str(dest_path))
                print(f"   ✅ Moved HTML: {html_file.name}")
                
            except Exception as e:
                print(f"   ❌ Error moving {html_file.name}: {e}")
        
        # Move remaining image files to archives
        image_extensions = {'.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff'}
        image_files = [f for f in self.root_dir.iterdir() 
                      if f.is_file() and f.suffix.lower() in image_extensions]
        for image_file in image_files:
            try:
                dest_path = archives_dir / "misc_images" / image_file.name
                dest_path.parent.mkdir(exist_ok=True)
                
                if dest_path.exists():
                    backup_path = dest_path.parent / f"{image_file.stem}_backup_{self.timestamp}{image_file.suffix}"
                    shutil.move(str(dest_path), str(backup_path))
                
                shutil.move(str(image_file), str(dest_path))
                print(f"   ✅ Moved image: {image_file.name}")
                
            except Exception as e:
                print(f"   ❌ Error moving {image_file.name}: {e}")
        
        print(f"✅ Organized {moved_dirs} output directories")
    
    def organize_assets(self):
        """Organize source assets and references"""
        
        print(f"\n🖼️ ORGANIZING ASSETS")
        print("-" * 40)
        
        assets_dir = self.root_dir / "assets"
        faces_dir = assets_dir / "faces"
        
        # Move the faces directory
        current_faces = self.root_dir / "faces"
        if current_faces.exists():
            try:
                if faces_dir.exists():
                    backup_path = assets_dir / f"faces_backup_{self.timestamp}"
                    shutil.move(str(faces_dir), str(backup_path))
                
                shutil.move(str(current_faces), str(faces_dir))
                print(f"   ✅ Moved: faces/ -> assets/faces/")
                
            except Exception as e:
                print(f"   ❌ Error moving faces: {e}")
        
        print("✅ Assets organized")
    
    def organize_environment(self):
        """Organize virtual environments"""
        
        print(f"\n🐍 ORGANIZING ENVIRONMENTS")
        print("-" * 40)
        
        env_dir = self.root_dir / "environment"
        
        env_patterns = ["*-env", "photo-compositing-env", "venv", ".venv"]
        moved_envs = 0
        
        for pattern in env_patterns:
            for env_path in self.root_dir.glob(pattern):
                if env_path.is_dir():
                    try:
                        dest_path = env_dir / env_path.name
                        
                        if dest_path.exists():
                            backup_path = env_dir / f"{env_path.name}_backup_{self.timestamp}"
                            shutil.move(str(dest_path), str(backup_path))
                        
                        shutil.move(str(env_path), str(dest_path))
                        print(f"   ✅ Moved: {env_path.name}")
                        moved_envs += 1
                        
                    except Exception as e:
                        print(f"   ❌ Error moving {env_path.name}: {e}")
        
        print(f"✅ Moved {moved_envs} environments")
    
    def organize_documentation(self):
        """Organize existing documentation"""
        
        print(f"\n📚 ORGANIZING DOCUMENTATION")
        print("-" * 40)
        
        docs_dir = self.root_dir / "docs"
        instructions_dir = docs_dir / "instructions"
        development_dir = docs_dir / "development"
        
        # Move .github folder content to instructions
        github_dir = self.root_dir / ".github"
        if github_dir.exists():
            try:
                for item in github_dir.iterdir():
                    dest_path = instructions_dir / item.name
                    shutil.copy2(str(item), str(dest_path))
                    print(f"   ✅ Copied: .github/{item.name}")
            except Exception as e:
                print(f"   ❌ Error copying .github: {e}")
        
        # Move standalone markdown files
        md_files = ["README.md", "*.md"]
        for pattern in md_files:
            for md_file in self.root_dir.glob(pattern):
                if md_file.parent == self.root_dir:  # Only root level
                    try:
                        dest_path = development_dir / md_file.name
                        
                        if dest_path.exists():
                            backup_path = development_dir / f"{md_file.stem}_backup_{self.timestamp}.md"
                            shutil.move(str(dest_path), str(backup_path))
                        
                        shutil.copy2(str(md_file), str(dest_path))
                        print(f"   ✅ Copied: {md_file.name}")
                        
                    except Exception as e:
                        print(f"   ❌ Error copying {md_file.name}: {e}")
        
        print("✅ Documentation organized")
    
    def create_organization_map(self):
        """Create a map of the new organization"""
        
        print(f"\n🗺️ CREATING ORGANIZATION MAP")
        print("-" * 40)
        
        organization_map = {
            "timestamp": self.timestamp,
            "organized_date": time.strftime("%Y-%m-%d %H:%M:%S"),
            "structure": {},
            "file_counts": {},
            "migration_log": []
        }
        
        # Count files in each directory
        for main_dir in self.structure.keys():
            main_path = self.root_dir / main_dir
            if main_path.exists():
                file_count = len(list(main_path.rglob("*")))
                organization_map["file_counts"][main_dir] = file_count
                organization_map["structure"][main_dir] = {
                    "description": self.structure[main_dir]["description"],
                    "files": file_count,
                    "subdirs": list(subdir.name for subdir in main_path.iterdir() if subdir.is_dir())
                }
        
        # Save organization map
        map_path = self.root_dir / "organization_map.json"
        with open(map_path, 'w') as f:
            json.dump(organization_map, f, indent=2)
        
        print(f"   ✅ Created: organization_map.json")
        print("✅ Organization map created")
        
        return organization_map
    
    def display_final_structure(self):
        """Display the final organized structure"""
        
        print(f"\n🌟 FINAL ORGANIZED STRUCTURE")
        print("=" * 60)
        
        def show_tree(path, prefix="", level=0):
            if level > 2:  # Limit depth
                return
                
            items = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name))
            
            for i, item in enumerate(items[:10]):  # Limit items shown
                is_last = i == len(items) - 1
                current_prefix = "└── " if is_last else "├── "
                
                if item.is_dir():
                    print(f"{prefix}{current_prefix}📁 {item.name}/")
                    next_prefix = prefix + ("    " if is_last else "│   ")
                    show_tree(item, next_prefix, level + 1)
                else:
                    print(f"{prefix}{current_prefix}📄 {item.name}")
        
        show_tree(self.root_dir)
        
        print("\n" + "=" * 60)
        print("🎯 ORGANIZATION COMPLETE!")
        print("✅ Professional project structure created")
        print("✅ All outputs properly categorized")
        print("✅ Scripts organized and accessible")
        print("✅ Documentation structured")
        print("✅ Ready for team collaboration")
    
    def organize_project(self):
        """Main organization function"""
        
        print("🧹" + "="*70 + "🧹")
        print("🏗️     FACECAMPAIGN PROJECT ORGANIZER     🏗️")
        print("🎯     Creating Professional Structure     🎯")
        print("🧹" + "="*70 + "🧹")
        
        # Step 1: Create directory structure
        self.create_directory_structure()
        
        # Step 2: Organize scripts
        self.organize_scripts()
        
        # Step 3: Organize outputs
        self.organize_outputs()
        
        # Step 4: Organize assets
        self.organize_assets()
        
        # Step 5: Organize environments
        self.organize_environment()
        
        # Step 6: Organize documentation
        self.organize_documentation()
        
        # Step 7: Create organization map
        org_map = self.create_organization_map()
        
        # Step 8: Display final structure
        self.display_final_structure()
        
        return org_map

def main():
    """Main function"""
    
    organizer = ProjectOrganizer()
    
    if len(os.sys.argv) > 1:
        command = os.sys.argv[1].lower()
        
        if command == "organize":
            result = organizer.organize_project()
            print(f"\n🌟 Project organization complete!")
            print(f"📊 Total directories: {len(result['structure'])}")
            print(f"📁 Files organized: {sum(result['file_counts'].values())}")
            
        elif command == "preview":
            organizer.create_directory_structure()
            print("📋 Directory structure preview created")
            
        else:
            print("❌ Unknown command")
    else:
        print("🧹 FaceCampaign Project Organizer")
        print("🎯 Clean up and organize project structure")
        print()
        print("Commands:")
        print("  python organize_project.py organize  # Full organization")
        print("  python organize_project.py preview   # Preview structure only")
        print()
        print("🌟 Creates professional, clean project structure")

if __name__ == "__main__":
    main()
