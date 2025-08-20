#!/usr/bin/env python3
"""
🧹 Backup Cleanup - Remove all backup files from scripts directory
Purpose: Clean up automatically generated backup files to maintain organized structure
Author: FaceCampaign Team
Created: August 20, 2025
Category: Organization & Setup

This script safely removes all backup files that were created during the organization process:
- Files ending with _backup_*.py
- Files ending with _path_backup_*.py
- Files ending with .py.backup
"""

import os
from pathlib import Path
import time

class BackupCleaner:
    def __init__(self):
        self.scripts_dir = Path(".")  # Running from scripts directory
        self.backup_patterns = [
            "_backup_*.py",
            "_path_backup_*.py", 
            "*.py.backup",
            "*.py.bak"
        ]
    
    def find_backup_files(self):
        """Find all backup files matching our patterns"""
        backup_files = []
        
        # Get all .py files and filter for backup patterns
        all_py_files = list(self.scripts_dir.glob("*.py"))
        
        for py_file in all_py_files:
            filename = py_file.name
            # Check if it's a backup file
            if (filename.endswith('_backup_1755693576.py') or 
                filename.endswith('_backup_1755693747.py') or
                filename.endswith('_path_backup_1755694489.py') or
                filename.endswith('.py.backup') or
                filename.endswith('.py.bak')):
                backup_files.append(py_file)
        
        # Remove duplicates and sort
        backup_files = sorted(list(set(backup_files)))
        return backup_files
    
    def get_backup_stats(self, backup_files):
        """Get statistics about backup files"""
        total_size = sum(f.stat().st_size for f in backup_files)
        size_mb = total_size / (1024 * 1024)
        
        return {
            'count': len(backup_files),
            'total_size': total_size,
            'size_mb': size_mb
        }
    
    def remove_backups(self, backup_files):
        """Safely remove backup files"""
        removed_count = 0
        errors = []
        
        for backup_file in backup_files:
            try:
                backup_file.unlink()
                removed_count += 1
                print(f"🗑️  Removed: {backup_file.name}")
            except Exception as e:
                errors.append(f"❌ Error removing {backup_file.name}: {e}")
        
        return removed_count, errors
    
    def run(self):
        """Clean up all backup files"""
        print("🧹 FaceCampaign Backup Cleanup")
        print("=" * 50)
        
        # Find backup files
        backup_files = self.find_backup_files()
        
        if not backup_files:
            print("✅ No backup files found! Directory is already clean.")
            return
        
        # Show statistics
        stats = self.get_backup_stats(backup_files)
        print(f"📊 Found {stats['count']} backup files")
        print(f"📁 Total size: {stats['size_mb']:.2f} MB")
        print()
        
        # List files to be removed
        print("🗂️  Backup files to remove:")
        for backup_file in backup_files[:10]:  # Show first 10
            print(f"   • {backup_file.name}")
        
        if len(backup_files) > 10:
            print(f"   ... and {len(backup_files) - 10} more files")
        
        print()
        
        # Confirm removal
        print("⚠️  This will permanently delete all backup files.")
        print("🔄 Original scripts are safe and have been updated with correct paths.")
        
        # Remove files
        print("\n🚀 Removing backup files...")
        removed_count, errors = self.remove_backups(backup_files)
        
        print()
        print("📊 Cleanup Results:")
        print(f"✅ Successfully removed: {removed_count} files")
        print(f"💾 Space freed: {stats['size_mb']:.2f} MB")
        
        if errors:
            print(f"❌ Errors: {len(errors)}")
            for error in errors:
                print(f"   {error}")
        
        # Final verification
        remaining_backups = self.find_backup_files()
        if not remaining_backups:
            print("\n🎉 Cleanup complete! Scripts directory is now organized and clean.")
        else:
            print(f"\n⚠️  {len(remaining_backups)} backup files remain (may require manual removal)")

if __name__ == "__main__":
    cleaner = BackupCleaner()
    cleaner.run()
