"""
Utility Functions Module
Provides logging, notifications, and file opening utilities.
"""

import os
import sys
import logging
import platform
import subprocess


def setup_logging():
    """Configure logging to output to terminal."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def show_notification(title, message):
    """
    Display a desktop notification.
    
    Args:
        title: Notification title
        message: Notification message
    """
    try:
        from plyer import notification
        notification.notify(
            title=title,
            message=message,
            app_name="Screenshot Notes",
            timeout=5
        )
    except Exception as e:
        logging.warning(f"Could not display notification: {e}")


def open_file(file_path):
    """
    Open a file in the default application.
    
    Args:
        file_path: Path to the file to open
    """
    try:
        system = platform.system()
        
        if system == "Windows":
            os.startfile(file_path)
        elif system == "Darwin":  # macOS
            subprocess.run(['open', file_path], check=True)
        else:  # Linux and others
            subprocess.run(['xdg-open', file_path], check=True)
            
    except Exception as e:
        logging.warning(f"Could not open file {file_path}: {e}")


def open_folder(folder_path):
    """
    Open a folder in the default file explorer.
    
    Args:
        folder_path: Path to the folder to open
    """
    try:
        system = platform.system()
        
        if system == "Windows":
            os.startfile(folder_path)
        elif system == "Darwin":  # macOS
            subprocess.run(['open', folder_path], check=True)
        else:  # Linux and others
            subprocess.run(['xdg-open', folder_path], check=True)
            
    except Exception as e:
        logging.warning(f"Could not open folder {folder_path}: {e}")
