#!/usr/bin/env python3
"""
Facebook Deactivator GUI Launcher
--------------------------------
Simple launcher script for the Facebook Deactivator GUI.
"""

import os
import sys
import subprocess

def main():
    """Launch the Facebook Deactivator GUI."""
    print("Launching Facebook Deactivator GUI...")
    
    # Check if the GUI script exists
    if not os.path.exists("facebook_deactivator_gui.py"):
        print("Error: facebook_deactivator_gui.py not found!")
        input("Press Enter to exit...")
        return
    
    # Run the GUI script
    subprocess.run([sys.executable, "facebook_deactivator_gui.py"])

if __name__ == "__main__":
    main()