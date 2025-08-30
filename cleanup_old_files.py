#!/usr/bin/env python3
"""
🗂️ Project Cleanup Script
Removes unnecessary files after AI Email Assistant integration
"""

import os
import shutil
import sys
from pathlib import Path

def get_folder_size(folder_path):
    """Calculate folder size in MB"""
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(folder_path):
            for filename in filenames:
                filepath = os.path.join(dirpath, filename)
                try:
                    total_size += os.path.getsize(filepath)
                except (OSError, FileNotFoundError):
                    pass
    except (OSError, FileNotFoundError):
        pass
    return total_size / (1024 * 1024)  # Convert to MB

def safe_remove(path, item_type="file"):
    """Safely remove file or folder"""
    try:
        if os.path.exists(path):
            if item_type == "folder":
                shutil.rmtree(path)
                print(f"✅ Removed folder: {path}")
            else:
                os.remove(path)
                print(f"✅ Removed file: {path}")
            return True
        else:
            print(f"⚠️ Not found: {path}")
            return False
    except Exception as e:
        print(f"❌ Error removing {path}: {e}")
        return False

def main():
    """Main cleanup function"""
    print("🚀 Starting Project Cleanup...")
    print("=" * 50)
    
    base_path = Path(r"f:\College\Subject Projects\DSS\AICTE")
    
    # Files and folders to remove
    cleanup_items = [
        {
            "path": base_path / "ai_email_assistant",
            "type": "folder",
            "reason": "Old separate AI assistant app (now integrated)",
            "priority": "high"
        },
        {
            "path": base_path / "flask_spam_detector" / "templates" / "chat_interface.html",
            "type": "file", 
            "reason": "Old cluttered interface (replaced with clean version)",
            "priority": "high"
        },
        {
            "path": base_path / "flask_spam_detector" / "static" / "css",
            "type": "folder",
            "reason": "Empty CSS folder (styles now inline)",
            "priority": "medium"
        },
        {
            "path": base_path / "flask_spam_detector" / "static" / "js", 
            "type": "folder",
            "reason": "Empty JS folder (scripts now inline)",
            "priority": "medium"
        },
        {
            "path": base_path / "cleanup.py",
            "type": "file",
            "reason": "One-time cleanup script (no longer needed)",
            "priority": "low"
        },
        {
            "path": base_path / "cleanup_script.bat",
            "type": "file", 
            "reason": "One-time cleanup script (no longer needed)",
            "priority": "low"
        }
    ]
    
    total_space_saved = 0
    removed_count = 0
    
    # Calculate space before cleanup
    print("📊 Calculating space usage...")
    for item in cleanup_items:
        if item["path"].exists():
            if item["type"] == "folder":
                size = get_folder_size(item["path"])
                if size > 0:
                    print(f"📁 {item['path'].name}: {size:.1f} MB")
                    total_space_saved += size
    
    print(f"\n💾 Total space to save: {total_space_saved:.1f} MB")
    print("\n🔍 Items to remove:")
    
    # List items to remove
    for i, item in enumerate(cleanup_items, 1):
        status = "✅ Found" if item["path"].exists() else "⚠️ Not found"
        print(f"{i}. {item['path'].name} - {item['reason']} [{status}]")
    
    # Ask for confirmation
    print("\n" + "="*50)
    
    # Check if auto-confirm flag is provided
    if len(sys.argv) > 1 and sys.argv[1] == "--auto":
        print("🤖 Auto-cleanup mode enabled")
        response = "y"
    else:
        response = input("🤔 Proceed with cleanup? (y/N): ").lower().strip()
    
    if response not in ['y', 'yes']:
        print("❌ Cleanup cancelled by user")
        return
    
    print("\n🧹 Starting cleanup...")
    print("-" * 30)
    
    # Perform cleanup
    for item in cleanup_items:
        if item["path"].exists():
            success = safe_remove(str(item["path"]), item["type"])
            if success:
                removed_count += 1
    
    # Remove empty static folder if both css and js folders were removed
    static_folder = base_path / "flask_spam_detector" / "static"
    if static_folder.exists() and not any(static_folder.iterdir()):
        safe_remove(str(static_folder), "folder")
        removed_count += 1
    
    # Summary
    print("\n" + "="*50)
    print("🎉 Cleanup Complete!")
    print(f"📁 Items removed: {removed_count}")
    print(f"💾 Space saved: ~{total_space_saved:.1f} MB")
    
    print("\n✅ Your project is now clean and optimized!")
    print("🚀 Current structure:")
    print("   ├── flask_spam_detector/ (Main app)")
    print("   ├── data sets/ (Training data)")
    print("   ├── pickle files/ (ML models)")
    print("   └── .git/ (Version control)")
    
    print("\n🌐 Access your app at: http://127.0.0.1:5000")
    print("📝 Professional AI Email Assistant ready!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n❌ Cleanup interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)
