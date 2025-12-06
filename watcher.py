"""
File System Watcher Module
Monitors a folder for new screenshot files and triggers processing.
"""

import time
import logging
from pathlib import Path
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


class ScreenshotHandler(FileSystemEventHandler):
    """Handles file system events for new screenshots."""
    
    # Supported image extensions
    IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg'}
    
    def __init__(self, callback):
        """
        Initialize the handler.
        
        Args:
            callback: Function to call when a new screenshot is detected
        """
        super().__init__()
        self.callback = callback
    
    def on_created(self, event):
        """
        Called when a file is created in the watched folder.
        
        Args:
            event: FileSystemEvent object
        """
        # Ignore directory creation events
        if event.is_directory:
            return
        
        file_path = Path(event.src_path)
        
        # Check if file has an image extension
        if file_path.suffix.lower() in self.IMAGE_EXTENSIONS:
            # Longer delay to ensure file is fully written (especially for large screenshots)
            time.sleep(1.0)
            
            # Verify file exists and is accessible before triggering callback
            if file_path.exists():
                try:
                    # Try to open the file to ensure it's fully written
                    with open(file_path, 'rb') as f:
                        f.read(1)  # Read just 1 byte to verify access
                    
                    # Trigger the callback
                    self.callback(str(file_path))
                except Exception as e:
                    logging.warning(f"File not ready yet: {file_path}, error: {e}")
            else:
                logging.warning(f"File disappeared: {file_path}")


def start_watching(folder_path, callback):
    """
    Start monitoring a folder for new screenshot files.
    
    Args:
        folder_path: Path to the folder to watch
        callback: Function to call when a new screenshot is detected
    """
    event_handler = ScreenshotHandler(callback)
    observer = Observer()
    observer.schedule(event_handler, folder_path, recursive=False)
    observer.start()
    
    try:
        # Keep the observer running
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    
    observer.join()
