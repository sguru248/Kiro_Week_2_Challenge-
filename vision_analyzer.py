"""
Vision Analysis Module
Analyzes screenshots directly using LLM with vision capabilities via LangChain.
No OCR needed - the LLM can see and understand the image directly.
"""

import logging
import base64
from pathlib import Path
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI


def encode_image(image_path):
    """
    Encode image to base64 for LLM vision API.
    
    Args:
        image_path: Path to the image file
        
    Returns:
        Base64 encoded image string
    """
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')


def analyze_screenshot(image_path, api_key):
    """
    Analyze a screenshot using LLM vision capabilities via LangChain.
    
    Args:
        image_path: Path to the screenshot file
        api_key: OpenRouter API key
        
    Returns:
        Dictionary with 'extracted_text' and 'summary' keys
    """
    try:
        import time
        from PIL import Image
        
        # Wait a bit for file to be fully written
        time.sleep(0.5)
        
        # Retry logic for file access
        max_retries = 3
        img = None
        for attempt in range(max_retries):
            try:
                img = Image.open(image_path)
                break
            except Exception as e:
                if attempt < max_retries - 1:
                    logging.warning(f"Attempt {attempt + 1} failed to open image, retrying...")
                    time.sleep(1)
                else:
                    raise
        
        if img is None:
            raise Exception("Could not open image after retries")
        
        # Convert to RGB if needed (remove alpha channel)
        if img.mode in ('RGBA', 'LA', 'P'):
            background = Image.new('RGB', img.size, (255, 255, 255))
            if img.mode == 'P':
                img = img.convert('RGBA')
            background.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
            img = background
        
        # Resize if too large (max 2048x2048 for better API compatibility)
        max_size = 2048
        if img.width > max_size or img.height > max_size:
            img.thumbnail((max_size, max_size), Image.Resampling.LANCZOS)
        
        # Save to temporary buffer and encode
        import io
        buffer = io.BytesIO()
        img.save(buffer, format='JPEG', quality=85)
        buffer.seek(0)
        base64_image = base64.b64encode(buffer.read()).decode('utf-8')
        
        # Initialize LangChain ChatOpenAI with OpenRouter
        llm = ChatOpenAI(
            model="openai/gpt-4o-mini",  # More reliable vision model
            openai_api_key=api_key,
            openai_api_base="https://openrouter.ai/api/v1",
            temperature=0.3,
            max_tokens=2000
        )
        
        # Create the vision prompt
        prompt = """You are an expert at analyzing screenshots and extracting information.

Please analyze this screenshot and provide:

1. **EXTRACTED TEXT**: All visible text in the image (transcribe everything you can read)
2. **SUMMARY**: A concise summary in bullet points of the key information, main ideas, or purpose of this screenshot

Format your response EXACTLY like this:

EXTRACTED TEXT:
[All the text you can see in the image]

SUMMARY:
• [Key point 1]
• [Key point 2]
• [Key point 3]

Be thorough with text extraction but concise with the summary. Focus on what's important."""

        # Create message with image
        message = HumanMessage(
            content=[
                {"type": "text", "text": prompt},
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:image/jpeg;base64,{base64_image}"
                    }
                }
            ]
        )
        
        # Get response from LLM
        logging.info("Analyzing screenshot with vision LLM...")
        response = llm.invoke([message])
        
        # Parse the response
        content = response.content
        
        # Split into extracted text and summary
        if "EXTRACTED TEXT:" in content and "SUMMARY:" in content:
            parts = content.split("SUMMARY:")
            extracted_text = parts[0].replace("EXTRACTED TEXT:", "").strip()
            summary = parts[1].strip()
        else:
            # Fallback if format is different
            extracted_text = content
            summary = "• Screenshot analyzed successfully"
        
        logging.info(f"Vision analysis complete: {len(extracted_text)} characters extracted")
        
        return {
            'extracted_text': extracted_text,
            'summary': summary
        }
        
    except FileNotFoundError:
        logging.error(f"Image file not found: {image_path}")
        return {
            'extracted_text': "Error: Image file not found",
            'summary': "• Could not analyze screenshot - file not found"
        }
        
    except Exception as e:
        logging.error(f"Error analyzing screenshot {image_path}: {e}")
        return {
            'extracted_text': f"Error analyzing image: {str(e)}",
            'summary': "• Screenshot analysis failed - see extracted text for error details"
        }
