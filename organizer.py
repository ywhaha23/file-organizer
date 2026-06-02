#!/usr/bin/env python3
"""File Organizer - Automatically organize files by type"""

import os
import shutil
import sys
from pathlib import Path

# File type categories
CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".xls", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".h"],
    "Executables": [".exe", ".msi", ".dmg", ".app", ".sh", ".bat"]
}

def get_category(extension):
    """Get category for file extension"""
    for category, extensions in CATEGORIES.items():
        if extension.lower() in extensions:
            return category
    return "Other"

def organize_files(directory):
    """Organize files in directory by type"""
    if not os.path.exists(directory):
        print(f"❌ Directory not found: {directory}")
        return
    
    organized = 0
    skipped = 0
    
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        
        # Skip directories
        if os.path.isdir(item_path):
            continue
        
        # Get file extension
        _, ext = os.path.splitext(item)
        if not ext:
            skipped += 1
            continue
        
        # Get category and create directory
        category = get_category(ext)
        category_dir = os.path.join(directory, category)
        os.makedirs(category_dir, exist_ok=True)
        
        # Move file
        dest_path = os.path.join(category_dir, item)
        if os.path.exists(dest_path):
            print(f"⚠️  Skipping {item} (already exists)")
            skipped += 1
            continue
        
        shutil.move(item_path, dest_path)
        print(f"📁 {item} → {category}/")
        organized += 1
    
    print(f"\n✅ Done! Organized {organized} files, skipped {skipped}")

def main():
    if len(sys.argv) < 2:
        # Default to current directory
        directory = os.getcwd()
    else:
        directory = sys.argv[1]
    
    print(f"🔍 Organizing files in: {directory}")
    organize_files(directory)

if __name__ == "__main__":
    main()
