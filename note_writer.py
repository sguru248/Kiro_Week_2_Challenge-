"""
Markdown Note Generation Module
Creates and saves formatted markdown notes.
"""

import logging
from datetime import datetime
from pathlib import Path


def generate_filename():
    """
    Generate a timestamped filename for the note.
    
    Returns:
        Filename string in format: YYYY-MM-DD_HH-MM-summary.md
    """
    now = datetime.now()
    return now.strftime("%Y-%m-%d_%H-%M-summary.md")


def create_markdown_content(extracted_text, summary, timestamp):
    """
    Create formatted markdown content for the note.
    
    Args:
        extracted_text: Raw OCR-extracted text
        summary: LLM-generated summary
        timestamp: Timestamp string for the heading
        
    Returns:
        Formatted markdown content as string
    """
    # Parse timestamp from filename format
    try:
        dt = datetime.strptime(timestamp, "%Y-%m-%d_%H-%M-summary.md")
        formatted_time = dt.strftime("%B %d, %Y at %I:%M %p")
    except:
        formatted_time = timestamp
    
    markdown = f"""# Notes from Screenshot — {formatted_time}

## Extracted Text

{extracted_text if extracted_text else "*No text extracted*"}

---

## Summary

{summary}
"""
    
    return markdown


def save_note(content, output_folder):
    """
    Save markdown content to a file in the output folder.
    
    Args:
        content: Markdown content to save
        output_folder: Path to the output folder
        
    Returns:
        Full path to the saved note file
    """
    try:
        # Ensure output folder exists
        output_path = Path(output_folder)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Generate filename and full path
        filename = generate_filename()
        file_path = output_path / filename
        
        # Write content to file
        file_path.write_text(content, encoding='utf-8')
        
        return str(file_path)
        
    except Exception as e:
        logging.error(f"Error saving note to {output_folder}: {e}")
        raise
