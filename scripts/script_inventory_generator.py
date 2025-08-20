#!/usr/bin/env python3
"""
📋 Script Inventory Generator - Auto-document all project scripts
Purpose: Automatically generate and maintain documentation for all scripts in the project
Author: FaceCampaign Team
Created: August 20, 2025

Features:
- Scans all Python scripts in the scripts/ directory
- Extracts docstrings and header comments for descriptions
- Generates a markdown inventory file
- Updates script headers with standard documentation format
- Excludes backup files from inventory
"""

import os
import ast
import re
from pathlib import Path
from datetime import datetime

class ScriptInventoryGenerator:
    def __init__(self):
        self.scripts_dir = Path(".")  # We're running from scripts/ directory
        self.docs_dir = Path("../docs/development")
        self.docs_dir.mkdir(parents=True, exist_ok=True)
        
        # Standard script header template
        self.header_template = '''#!/usr/bin/env python3
"""
{title}
Purpose: {purpose}
Author: FaceCampaign Team
Created: {date}
Category: {category}

{description}
"""
'''

    def extract_script_info(self, file_path):
        """Extract documentation information from a Python script"""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Try to parse the AST to get docstring
            try:
                tree = ast.parse(content)
                docstring = ast.get_docstring(tree)
            except:
                docstring = None
            
            # Extract header comment if no docstring
            if not docstring:
                lines = content.split('\n')
                comment_lines = []
                for line in lines:
                    if line.strip().startswith('#') or line.strip().startswith('"""'):
                        comment_lines.append(line.strip().lstrip('#').lstrip('"').strip())
                    elif line.strip() and not line.strip().startswith('#'):
                        break
                docstring = ' '.join(comment_lines) if comment_lines else "No description available"
            
            # Extract title and purpose from docstring
            lines = docstring.split('\n') if docstring else []
            title = lines[0].strip() if lines else file_path.stem.replace('_', ' ').title()
            
            # Look for purpose/goal keywords
            purpose = "No purpose specified"
            for line in lines:
                if any(keyword in line.lower() for keyword in ['purpose:', 'goal:', 'description:']):
                    purpose = line.split(':', 1)[1].strip() if ':' in line else line.strip()
                    break
            
            return {
                'title': title,
                'purpose': purpose,
                'docstring': docstring,
                'size': file_path.stat().st_size,
                'modified': datetime.fromtimestamp(file_path.stat().st_mtime).strftime('%Y-%m-%d %H:%M')
            }
        except Exception as e:
            return {
                'title': file_path.stem.replace('_', ' ').title(),
                'purpose': f"Error reading file: {str(e)}",
                'docstring': "Unable to parse documentation",
                'size': 0,
                'modified': "Unknown"
            }

    def categorize_script(self, filename):
        """Categorize script based on filename patterns"""
        name = filename.lower()
        
        if any(word in name for word in ['organize', 'clean', 'setup']):
            return "🧹 Organization & Setup"
        elif any(word in name for word in ['ai', 'generator', 'model']):
            return "🤖 AI & Generation"
        elif any(word in name for word in ['compositor', 'blend', 'align']):
            return "🎨 Image Processing"
        elif any(word in name for word in ['campaign', 'workflow', 'batch']):
            return "📋 Campaign Tools"
        elif any(word in name for word in ['test', 'demo', 'validation']):
            return "🧪 Testing & Demo"
        elif any(word in name for word in ['quality', 'enhance', 'hd']):
            return "✨ Quality Enhancement"
        elif any(word in name for word in ['slider', 'interactive']):
            return "🎭 Interactive Features"
        else:
            return "🔧 Utilities"

    def generate_inventory(self):
        """Generate complete script inventory"""
        scripts = []
        
        # Get all Python files, excluding backups
        for py_file in self.scripts_dir.glob("*.py"):
            if not any(backup_word in py_file.name for backup_word in ['backup', '_path_backup']):
                info = self.extract_script_info(py_file)
                info['filename'] = py_file.name
                info['category'] = self.categorize_script(py_file.name)
                scripts.append(info)
        
        # Sort by category, then by name
        scripts.sort(key=lambda x: (x['category'], x['filename']))
        
        return scripts

    def create_inventory_markdown(self, scripts):
        """Create markdown documentation of all scripts"""
        content = f"""# 📋 FaceCampaign Script Inventory
*Auto-generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*

This document provides a comprehensive overview of all Python scripts in the FaceCampaign project.

## 📊 Quick Stats
- **Total Scripts**: {len(scripts)}
- **Categories**: {len(set(script['category'] for script in scripts))}
- **Total Size**: {sum(script['size'] for script in scripts):,} bytes

## 📑 Script Categories

"""
        
        # Group by category
        categories = {}
        for script in scripts:
            cat = script['category']
            if cat not in categories:
                categories[cat] = []
            categories[cat].append(script)
        
        # Generate documentation for each category
        for category, cat_scripts in categories.items():
            content += f"### {category}\n\n"
            content += "| Script | Purpose | Size | Modified |\n"
            content += "|--------|---------|------|----------|\n"
            
            for script in cat_scripts:
                # Clean up purpose for table display
                purpose = script['purpose'][:80] + "..." if len(script['purpose']) > 80 else script['purpose']
                purpose = purpose.replace('|', '\\|')  # Escape pipes for markdown
                
                size_kb = f"{script['size'] / 1024:.1f}KB" if script['size'] > 0 else "0KB"
                
                content += f"| `{script['filename']}` | {purpose} | {size_kb} | {script['modified']} |\n"
            
            content += "\n"
        
        content += """
## 🚀 Usage Instructions

### Running Scripts
```bash
# From project root
python scripts/script_name.py

# From scripts directory
cd scripts
python script_name.py
```

### Script Documentation Standards
All scripts should follow this header format:
```python
#!/usr/bin/env python3
\"\"\"
Script Title - Brief Description
Purpose: What this script accomplishes
Author: FaceCampaign Team
Created: YYYY-MM-DD
Category: Main category

Detailed description of functionality,
usage instructions, and any important notes.
\"\"\"
```

## 🔧 Maintenance

This inventory is automatically generated by `script_inventory_generator.py`.
To update the documentation:

```bash
cd scripts
python script_inventory_generator.py
```

## 📋 Script Standards Checklist

For each script, ensure:
- [ ] Proper shebang line (`#!/usr/bin/env python3`)
- [ ] Complete docstring with purpose
- [ ] Category classification
- [ ] Error handling
- [ ] Relative path usage
- [ ] Clear variable names
- [ ] Commented complex logic

---
*Generated by FaceCampaign Script Inventory System*
"""
        
        return content

    def update_script_headers(self, scripts):
        """Update scripts that lack proper documentation headers"""
        updated_count = 0
        
        for script in scripts:
            file_path = self.scripts_dir / script['filename']
            
            # Read current content
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check if it already has a proper header
                if not content.startswith('#!/usr/bin/env python3') or '"""' not in content[:500]:
                    # Create backup
                    backup_path = file_path.with_suffix('.py.backup_header')
                    with open(backup_path, 'w', encoding='utf-8') as f:
                        f.write(content)
                    
                    # Generate new header
                    new_header = self.header_template.format(
                        title=script['title'],
                        purpose=script['purpose'],
                        date=datetime.now().strftime('%Y-%m-%d'),
                        category=script['category'],
                        description=script.get('docstring', 'Enhanced script with proper documentation.')
                    )
                    
                    # Remove old shebang if exists
                    if content.startswith('#!'):
                        content = '\n'.join(content.split('\n')[1:])
                    
                    # Write updated content
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(new_header + '\n' + content)
                    
                    updated_count += 1
                    print(f"✅ Updated header for {script['filename']}")
            
            except Exception as e:
                print(f"❌ Error updating {script['filename']}: {e}")
        
        return updated_count

    def run(self):
        """Generate complete script inventory and documentation"""
        print("🚀 Generating FaceCampaign Script Inventory...")
        
        # Generate inventory
        scripts = self.generate_inventory()
        print(f"📋 Found {len(scripts)} scripts to document")
        
        # Create markdown documentation
        markdown_content = self.create_inventory_markdown(scripts)
        
        # Save to docs
        inventory_file = self.docs_dir / "script-inventory.md"
        with open(inventory_file, 'w', encoding='utf-8') as f:
            f.write(markdown_content)
        
        print(f"📄 Script inventory saved to {inventory_file}")
        
        # Optionally update script headers
        print("\n🔧 Would you like to update script headers with proper documentation?")
        print("This will create backups and add standard headers to scripts that need them.")
        
        # For now, just report what would be updated
        needs_update = []
        for script in scripts:
            file_path = self.scripts_dir / script['filename']
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                if not content.startswith('#!/usr/bin/env python3') or '"""' not in content[:500]:
                    needs_update.append(script['filename'])
            except:
                continue
        
        print(f"📊 Scripts needing header updates: {len(needs_update)}")
        if needs_update:
            print("Scripts to update:", ', '.join(needs_update[:10]))
            if len(needs_update) > 10:
                print(f"... and {len(needs_update) - 10} more")
        
        return inventory_file

if __name__ == "__main__":
    generator = ScriptInventoryGenerator()
    inventory_file = generator.run()
    print(f"\n✅ Script inventory complete! Check {inventory_file}")
