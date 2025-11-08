#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utility to check which fonts support the Unicode characters used in the application
"""

import tkinter as tk
from tkinter import font

def check_font_support():
    """Check which fonts support our Unicode characters"""
    # Unicode characters we're using
    unicode_chars = [
        "➕",  # U+2795: Heavy Plus Sign
        "✏️",  # U+270F: Pencil
        "🗑️",  # U+1F5D1: Wastebasket
        "🔄",  # U+1F504: Anticlockwise Downwards and Upwards Open Circle Arrows
        "🎵",  # U+1F3B5: Musical Note
        "❌",  # U+274C: Cross Mark
        "✅",  # U+2705: White Heavy Check Mark
        "⏰",  # U+23F0: Alarm Clock
        "⚙️"   # U+2699: Gear
    ]
    
    root = tk.Tk()
    root.withdraw()  # Hide the main window
    
    # Get all available font families
    available_fonts = list(font.families())
    available_fonts.sort()
    
    print("Checking font support for Unicode characters...")
    print("=" * 60)
    
    # Test each font for Unicode support
    supported_fonts = []
    
    for font_family in available_fonts:
        try:
            test_font = font.Font(family=font_family, size=12)
            supports_all = True
            
            for char in unicode_chars:
                # Check if font can measure the character (indicates support)
                try:
                    width = test_font.measure(char)
                    if width == 0:
                        supports_all = False
                        break
                except:
                    supports_all = False
                    break
            
            if supports_all:
                supported_fonts.append(font_family)
                print(f"✓ {font_family} - SUPPORTS all Unicode characters")
            else:
                print(f"  {font_family} - Missing some Unicode support")
                
        except Exception as e:
            print(f"  {font_family} - Error: {e}")
    
    print("\n" + "=" * 60)
    print(f"Found {len(supported_fonts)} fonts that support all Unicode characters:")
    
    # Prioritize common fonts
    preferred_fonts = [
        "DejaVu Sans", "Noto Sans", "Arial Unicode MS", "Segoe UI Emoji",
        "Symbola", "FreeSans", "Liberation Sans", "Ubuntu", "Cantarell"
    ]
    
    for pref_font in preferred_fonts:
        if pref_font in supported_fonts:
            print(f"\n🎯 RECOMMENDED: {pref_font}")
            break
    else:
        if supported_fonts:
            print(f"\n🎯 RECOMMENDED: {supported_fonts[0]}")
        else:
            print("\n❌ No fonts found that support all Unicode characters")
            print("   Using fallback text mode")
    
    root.destroy()
    return supported_fonts

if __name__ == "__main__":
    check_font_support()