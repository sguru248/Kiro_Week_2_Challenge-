"""
OCR Text Extraction Module
Extracts text from images using Tesseract OCR.
"""

import logging
from pathlib import Path
from PIL import Image
import pytesseract

# Set Tesseract path for Windows
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


def extract_text(image_path):
    """
    Extract text from an image using Tesseract OCR.
    
    Args:
        image_path: Path to the image file
        
    Returns:
        Extracted text as a string, or empty string on failure
    """
    try:
        # Open the image
        image = Image.open(image_path)
        
        # Extract text using Tesseract
        text = pytesseract.image_to_string(image)
        
        # Handle empty results
        if not text or not text.strip():
            logging.warning(f"No text extracted from {image_path}")
            return ""
        
        return text.strip()
        
    except pytesseract.TesseractNotFoundError:
        logging.error(
            "Tesseract OCR is not installed or not in PATH. "
            "Please install Tesseract: https://github.com/tesseract-ocr/tesseract"
        )
        return ""
        
    except FileNotFoundError:
        logging.error(f"Image file not found: {image_path}")
        return ""
        
    except Exception as e:
        logging.error(f"Error extracting text from {image_path}: {e}")
        return ""
