"""
Screenshot Note Automation - Main Entry Point
Orchestrates the complete workflow from screenshot detection to note creation.
"""

import os
import sys
import logging
from pathlib import Path
from dotenv import load_dotenv

from watcher import start_watching
from vision_analyzer import analyze_screenshot
from note_writer import save_note, create_markdown_content, generate_filename
from utils import setup_logging, show_notification, open_file, open_folder


def load_config():
    """Load and validate environment variables from .env file."""
    load_dotenv()
    
    config = {
        'openrouter_key': os.getenv('OPENROUTER_KEY'),
        'screenshot_folder': os.getenv('SCREENSHOT_FOLDER_PATH'),
        'output_notes_folder': os.getenv('OUTPUT_NOTES_PATH'),
    }
    
    # Validate required variables
    missing = [key for key, value in config.items() if not value]
    if missing:
        logging.error(f"Missing required environment variables: {', '.join(missing)}")
        logging.error("Please create a .env file based on .env.example")
        sys.exit(1)
    
    return config


def process_screenshot(file_path, config):
    """
    Process a single screenshot through the complete pipeline.
    
    Args:
        file_path: Path to the screenshot file
        config: Configuration dictionary with API keys and paths
    """
    try:
        logging.info(f"Screenshot detected: {file_path}")
        
        # Step 1: Analyze screenshot using Vision LLM (extracts text + generates summary in one call)
        result = analyze_screenshot(file_path, config['openrouter_key'])
        extracted_text = result['extracted_text']
        summary = result['summary']
        
        logging.info(f"Vision analysis complete: {len(extracted_text)} characters extracted")
        
        # Step 2: Create and save markdown note
        timestamp = generate_filename()
        markdown_content = create_markdown_content(extracted_text, summary, timestamp)
        note_path = save_note(markdown_content, config['output_notes_folder'])
        logging.info(f"Note saved: {note_path}")
        
        # Step 3: Show notification
        show_notification(
            "Screenshot Note Created",
            "Screenshot analyzed successfully!"
        )
        
        # Step 4: Open notes folder and file
        open_folder(config['output_notes_folder'])
        open_file(note_path)
        
    except Exception as e:
        logging.error(f"Error processing screenshot {file_path}: {e}", exc_info=True)


def main():
    """Main entry point - start the screenshot monitoring system."""
    setup_logging()
    
    logging.info("Starting Screenshot Note Automation System...")
    
    # Load configuration
    config = load_config()
    
    # Validate screenshot folder exists
    screenshot_folder = Path(config['screenshot_folder'])
    if not screenshot_folder.exists():
        logging.error(f"Screenshot folder does not exist: {screenshot_folder}")
        sys.exit(1)
    
    # Create notes folder if it doesn't exist
    notes_folder = Path(config['output_notes_folder'])
    notes_folder.mkdir(parents=True, exist_ok=True)
    logging.info(f"Notes will be saved to: {notes_folder.resolve()}")
    
    # Start watching for screenshots
    logging.info(f"Watching for screenshots in: {screenshot_folder.resolve()}")
    logging.info("Press Ctrl+C to stop...")
    
    try:
        start_watching(
            str(screenshot_folder),
            lambda path: process_screenshot(path, config)
        )
    except KeyboardInterrupt:
        logging.info("Shutting down...")
        sys.exit(0)


if __name__ == "__main__":
    main()
