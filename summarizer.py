"""
LLM Summarization Module
Generates concise summaries using OpenRouter API.
"""

import logging
import requests


# OpenRouter API configuration
OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "google/gemma-2-9b-it:free"
TIMEOUT = 30


def build_prompt(text):
    """
    Construct the LLM prompt for summarization.
    
    Args:
        text: The OCR-extracted text to summarize
        
    Returns:
        Formatted prompt string
    """
    return f"""You are a concise AI note-taker. Summarize the following OCR text into clean bullet points.

Remove irrelevant lines, repeated words, timestamps, UI texts, and OCR errors.
Focus on main ideas only. Keep it brief and actionable.

Text to summarize:
{text}"""


def summarize_text(text, api_key):
    """
    Generate a summary using OpenRouter LLM API.
    
    Args:
        text: The text to summarize
        api_key: OpenRouter API key
        
    Returns:
        Summary text, or original text as fallback on failure
    """
    # Handle empty text
    if not text or not text.strip():
        logging.warning("Empty text provided for summarization")
        return "No text extracted from screenshot."
    
    try:
        # Prepare API request
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": DEFAULT_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": build_prompt(text)
                }
            ]
        }
        
        # Make API request
        response = requests.post(
            OPENROUTER_API_URL,
            headers=headers,
            json=payload,
            timeout=TIMEOUT
        )
        
        # Check for successful response
        if response.status_code == 200:
            result = response.json()
            summary = result['choices'][0]['message']['content']
            return summary.strip()
        else:
            logging.error(f"OpenRouter API error: {response.status_code} - {response.text}")
            return f"*Summary unavailable (API error). Raw text below:*\n\n{text}"
            
    except requests.exceptions.Timeout:
        logging.error("OpenRouter API request timed out")
        return f"*Summary unavailable (timeout). Raw text below:*\n\n{text}"
        
    except requests.exceptions.RequestException as e:
        logging.error(f"Network error calling OpenRouter API: {e}")
        return f"*Summary unavailable (network error). Raw text below:*\n\n{text}"
        
    except Exception as e:
        logging.error(f"Unexpected error during summarization: {e}")
        return f"*Summary unavailable (error). Raw text below:*\n\n{text}"
