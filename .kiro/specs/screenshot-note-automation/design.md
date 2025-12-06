# Design Document

## Overview

The Screenshot Note Automation System is a Python application that monitors a designated folder for new screenshot images, extracts text using Tesseract OCR, generates AI-powered summaries via OpenRouter's LLM API, and creates organized markdown notes with desktop notifications and automatic file opening. The system is designed to be cross-platform, modular, and resilient to failures.

## Architecture

The system follows a modular, event-driven architecture with clear separation of concerns:

```
┌─────────────────┐
│   main.py       │  Entry point, orchestration
└────────┬────────┘
         │
         ├──────────────────────────────────────┐
         │                                      │
┌────────▼────────┐                   ┌────────▼────────┐
│  watcher.py     │                   │   utils.py      │
│  (File Monitor) │                   │  (Shared Utils) │
└────────┬────────┘                   └─────────────────┘
         │
         │ New file detected
         │
┌────────▼────────┐
│  ocr.py         │
│  (Text Extract) │
└────────┬────────┘
         │
         │ Extracted text
         │
┌────────▼────────┐
│ summarizer.py   │
│ (LLM API)       │
└────────┬────────┘
         │
         │ Summary text
         │
┌────────▼────────┐
│ note_writer.py  │
│ (MD Generator)  │
└────────┬────────┘
         │
         │ Note created
         │
┌────────▼────────┐
│ Notifications   │
│ File Opening    │
└─────────────────┘
```

### Key Architectural Decisions

1. **Event-Driven Processing**: The watchdog library provides file system events that trigger the processing pipeline
2. **Synchronous Pipeline**: Each step completes before the next begins, ensuring data consistency
3. **Graceful Degradation**: Failures in non-critical components (notifications, file opening) don't stop the pipeline
4. **Environment-Based Configuration**: All paths and credentials are externalized to .env file

## Components and Interfaces

### 1. main.py (Orchestrator)

**Responsibilities:**
- Load environment variables
- Validate configuration
- Initialize the folder watcher
- Coordinate the processing pipeline when new files are detected

**Key Functions:**
```python
def load_config() -> dict
    """Load and validate environment variables"""
    
def process_screenshot(file_path: str) -> None
    """Orchestrate the full processing pipeline"""
    
def main() -> None
    """Entry point - start the watcher"""
```

### 2. watcher.py (File System Monitor)

**Responsibilities:**
- Monitor the screenshot folder for new .png, .jpg, .jpeg files
- Filter out non-image files
- Trigger callback when new images are detected

**Key Classes:**
```python
class ScreenshotHandler(FileSystemEventHandler):
    """Handles file system events for new screenshots"""
    
    def __init__(self, callback: Callable[[str], None])
    def on_created(self, event) -> None
```

**Key Functions:**
```python
def start_watching(folder_path: str, callback: Callable[[str], None]) -> None
    """Start monitoring the folder"""
```

### 3. ocr.py (Text Extraction)

**Responsibilities:**
- Extract text from image files using Tesseract
- Handle OCR errors gracefully
- Return extracted text or empty string on failure

**Key Functions:**
```python
def extract_text(image_path: str) -> str
    """Extract text from image using Tesseract OCR"""
```

**Dependencies:**
- pytesseract (Python wrapper)
- Tesseract OCR (system binary)
- Pillow (image loading)

### 4. summarizer.py (LLM Integration)

**Responsibilities:**
- Send extracted text to OpenRouter API
- Use optimized prompt for concise summarization
- Handle API failures with fallback behavior
- Implement timeout and retry logic

**Key Functions:**
```python
def summarize_text(text: str, api_key: str) -> str
    """Generate summary using OpenRouter LLM"""
    
def build_prompt(text: str) -> str
    """Construct the LLM prompt"""
```

**API Configuration:**
- Endpoint: https://openrouter.ai/api/v1/chat/completions
- Default Model: google/gemma-2-9b-it:free
- Timeout: 30 seconds
- Fallback: Return original text if API fails

**Prompt Template:**
```
You are a concise AI note-taker. Summarize the following OCR text into clean bullet points.

Remove irrelevant lines, repeated words, timestamps, UI texts, and OCR errors.
Focus on main ideas only. Keep it brief and actionable.

Text to summarize:
{extracted_text}
```

### 5. note_writer.py (Markdown Generation)

**Responsibilities:**
- Generate markdown content with proper formatting
- Create timestamped filenames
- Save files to the notes folder
- Ensure notes folder exists

**Key Functions:**
```python
def generate_filename() -> str
    """Create timestamped filename: YYYY-MM-DD_HH-MM-summary.md"""
    
def create_markdown_content(extracted_text: str, summary: str, timestamp: str) -> str
    """Generate formatted markdown content"""
    
def save_note(content: str, output_folder: str) -> str
    """Save markdown file and return full path"""
```

**Markdown Template:**
```markdown
# Notes from Screenshot — {timestamp}

## Extracted Text

{raw_ocr_text}

---

## Summary

{llm_summary}
```

### 6. utils.py (Shared Utilities)

**Responsibilities:**
- Desktop notifications
- Cross-platform file/folder opening
- Logging utilities
- Path validation

**Key Functions:**
```python
def show_notification(title: str, message: str) -> None
    """Display desktop notification"""
    
def open_file(file_path: str) -> None
    """Open file in default application"""
    
def open_folder(folder_path: str) -> None
    """Open folder in file explorer"""
    
def setup_logging() -> None
    """Configure logging to terminal"""
```

## Data Models

### Configuration

```python
@dataclass
class Config:
    openrouter_key: str
    screenshot_folder: str
    output_notes_folder: str
    llm_model: str = "google/gemma-2-9b-it:free"
    llm_timeout: int = 30
```

### Processing Result

```python
@dataclass
class ProcessingResult:
    success: bool
    file_path: str
    extracted_text: str
    summary: str
    note_path: Optional[str]
    error: Optional[str]
```

## Correctness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*


### Property 1: Image file detection
*For any* image file with extension .png, .jpg, or .jpeg created in the Screenshot Folder, the watcher should detect it within 2 seconds and trigger the processing callback.
**Validates: Requirements 1.1, 1.2, 1.3**

### Property 2: Non-image file filtering
*For any* non-image file created in the Screenshot Folder, the watcher should ignore it and not trigger the processing callback.
**Validates: Requirements 1.5**

### Property 3: OCR error resilience
*For any* OCR processing failure (corrupted image, missing file, etc.), the system should log the error and continue monitoring without crashing.
**Validates: Requirements 2.3**

### Property 4: LLM fallback behavior
*For any* LLM API failure or timeout, the system should use the raw OCR text as the summary content and continue processing.
**Validates: Requirements 3.5**

### Property 5: Filename format compliance
*For any* generated markdown note, the filename should match the format YYYY-MM-DD_HH-MM-summary.md where YYYY-MM-DD represents a valid date and HH-MM represents valid time.
**Validates: Requirements 4.1**

### Property 6: Markdown structure completeness
*For any* generated markdown note, the content should include: (1) a heading with timestamp, (2) an "Extracted Text" section with the OCR output, and (3) a "Summary" section with the LLM summary.
**Validates: Requirements 4.2, 4.3, 4.4**

### Property 7: Output location correctness
*For any* saved markdown note, the file should be located in the Notes Folder specified in the OUTPUT_NOTES_PATH environment variable.
**Validates: Requirements 4.5**

### Property 8: Notification resilience
*For any* notification system failure, the system should log a warning and continue operation without crashing.
**Validates: Requirements 5.3**

### Property 9: File opening resilience
*For any* file or folder opening failure, the system should log the error and continue monitoring without crashing.
**Validates: Requirements 6.3**

### Property 10: Missing configuration handling
*For any* missing required environment variable (OPENROUTER_KEY, SCREENSHOT_FOLDER_PATH, or OUTPUT_NOTES_PATH), the system should log an error message and exit gracefully without crashing.
**Validates: Requirements 7.5**

### Property 11: Pipeline data flow
*For any* successfully processed screenshot, the extracted OCR text should be passed to the summarizer, and both the OCR text and summary should appear in the final markdown note.
**Validates: Requirements 2.5, 4.3, 4.4**

## Error Handling

The system implements multiple layers of error handling to ensure resilience:

### 1. Configuration Errors
- **Missing .env file**: Log error and exit with clear message
- **Missing required variables**: Log specific missing variables and exit
- **Invalid paths**: Validate paths exist or can be created, log error if not

### 2. File System Errors
- **Screenshot folder doesn't exist**: Log error and exit during startup
- **Cannot create notes folder**: Attempt to create, log error if fails
- **File access errors**: Log error and skip that file, continue monitoring

### 3. OCR Errors
- **Tesseract not installed**: Log error with installation instructions
- **Corrupted image**: Log error, skip file, continue monitoring
- **Empty OCR result**: Proceed with empty string, log warning

### 4. LLM API Errors
- **Network timeout**: Retry once, then use fallback (raw OCR text)
- **API key invalid**: Log error, use fallback
- **Rate limiting**: Log error, use fallback
- **Malformed response**: Log error, use fallback

### 5. File Writing Errors
- **Cannot write markdown file**: Log error with path details
- **Disk full**: Log error, continue monitoring

### 6. Notification/Opening Errors
- **Notification library unavailable**: Log warning, continue
- **Cannot open file/folder**: Log warning, continue

### Error Logging Format
All errors should be logged with:
- Timestamp
- Error type/component
- Error message
- File path (if applicable)
- Stack trace (for unexpected errors)

## Testing Strategy

The system will use a dual testing approach combining unit tests and property-based tests to ensure comprehensive coverage.

### Unit Testing

Unit tests will verify specific examples and integration points:

1. **Configuration Loading**
   - Test loading valid .env file
   - Test missing required variables
   - Test invalid path formats

2. **File Detection**
   - Test detection of .png, .jpg, .jpeg files
   - Test ignoring of non-image files
   - Test handling of rapid file creation

3. **OCR Processing**
   - Test extraction from sample images with known text
   - Test handling of empty images
   - Test error handling for corrupted files

4. **LLM Integration**
   - Test API request formatting
   - Test response parsing
   - Test fallback on API failure

5. **Markdown Generation**
   - Test filename generation with known timestamps
   - Test content formatting with sample data
   - Test file saving to output folder

6. **Utilities**
   - Test notification triggering
   - Test file/folder opening on different OS
   - Test logging output

### Property-Based Testing

Property-based tests will verify universal properties across many random inputs using the **Hypothesis** library for Python.

**Configuration:**
- Each property test should run a minimum of 100 iterations
- Use Hypothesis strategies to generate random but valid test data
- Tag each test with the format: `# Feature: screenshot-note-automation, Property {number}: {property_text}`

**Properties to Test:**

1. **Property 1: Image file detection** - Generate random image filenames with valid extensions, verify detection
2. **Property 2: Non-image file filtering** - Generate random non-image filenames, verify they're ignored
3. **Property 3: OCR error resilience** - Generate various error conditions, verify system continues
4. **Property 4: LLM fallback behavior** - Simulate API failures, verify fallback to raw text
5. **Property 5: Filename format compliance** - Generate notes at random times, verify filename regex match
6. **Property 6: Markdown structure completeness** - Generate random OCR/summary pairs, verify all sections present
7. **Property 7: Output location correctness** - Generate notes with various configs, verify output path
8. **Property 8: Notification resilience** - Simulate notification failures, verify system continues
9. **Property 9: File opening resilience** - Simulate opening failures, verify system continues
10. **Property 10: Missing configuration handling** - Generate various incomplete configs, verify graceful exit
11. **Property 11: Pipeline data flow** - Generate random text, verify it flows through pipeline correctly

### Integration Testing

End-to-end tests will verify the complete workflow:
- Place test screenshot in watched folder
- Verify markdown note is created with correct content
- Verify notification is displayed
- Verify files are opened
- Clean up test artifacts

### Test Environment Setup

- Mock external dependencies (OpenRouter API) for unit tests
- Use temporary directories for file system tests
- Provide sample images with known OCR content
- Use test .env files with safe configuration

## Implementation Notes

### Dependencies

**Core Libraries:**
- `watchdog` (>=3.0.0) - File system monitoring
- `pytesseract` (>=0.3.10) - OCR wrapper
- `Pillow` (>=10.0.0) - Image processing
- `python-dotenv` (>=1.0.0) - Environment variable loading
- `requests` (>=2.31.0) - HTTP client for API calls
- `plyer` (>=2.1.0) - Cross-platform notifications

**System Requirements:**
- Python 3.8+
- Tesseract OCR binary installed on system

### Cross-Platform Considerations

**File Opening:**
```python
# Windows
os.startfile(path)

# macOS
subprocess.run(['open', path])

# Linux
subprocess.run(['xdg-open', path])
```

**Path Handling:**
- Use `pathlib.Path` for all path operations
- Normalize paths with `Path.resolve()`
- Use forward slashes in .env.example

**Notifications:**
- plyer provides unified API across platforms
- Fallback to console logging if notifications unavailable

### Performance Considerations

- **File Detection Latency**: watchdog typically detects files within 100-500ms
- **OCR Processing**: Varies by image size, typically 1-5 seconds
- **LLM API**: Typically 2-10 seconds depending on text length
- **Total Pipeline**: Expect 5-20 seconds per screenshot

### Security Considerations

- API keys stored in .env file (not committed to version control)
- .env file should have restricted permissions (600 on Unix)
- Validate file paths to prevent directory traversal
- Sanitize filenames to prevent injection attacks
- Use HTTPS for all API communication

### Scalability Considerations

- System processes one file at a time (synchronous)
- For high-volume scenarios, consider async processing with queue
- Current design suitable for typical screenshot workflows (< 10/hour)

## Future Enhancements

Potential improvements for future versions:

1. **Batch Processing**: Process multiple screenshots simultaneously
2. **Custom Prompts**: Allow users to customize LLM summarization prompts
3. **Multiple LLM Providers**: Support for other APIs (OpenAI, Anthropic, local models)
4. **OCR Language Selection**: Support for non-English text
5. **Tag Extraction**: Automatically extract and tag key topics
6. **Search Interface**: Web UI for searching through generated notes
7. **Cloud Sync**: Optional sync to cloud storage services
8. **Mobile Integration**: Companion mobile app for screenshot capture
