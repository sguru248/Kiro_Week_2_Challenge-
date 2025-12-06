# 🏗️ System Architecture

## High-Level Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    Screenshot Folder                         │
│              (User takes screenshots here)                   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ New .png/.jpg/.jpeg file
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    watcher.py                                │
│              (watchdog FileSystemEventHandler)               │
│                                                              │
│  • Monitors folder for new files                            │
│  • Filters for image extensions                             │
│  • Triggers callback on detection                           │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ File path
                         │
                         ▼
┌─────────────────────────────────────────────────────────────┐
│                    main.py                                   │
│              (process_screenshot function)                   │
│                                                              │
│  Orchestrates the complete pipeline:                        │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │
        ┌────────────────┼────────────────┐
        │                │                │
        ▼                ▼                ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│   ocr.py     │  │summarizer.py │  │note_writer.py│
│              │  │              │  │              │
│ Tesseract    │  │ OpenRouter   │  │ Markdown     │
│ OCR          │  │ LLM API      │  │ Generation   │
│              │  │              │  │              │
│ • Load image │  │ • Build      │  │ • Format     │
│ • Extract    │  │   prompt     │  │   content    │
│   text       │  │ • Call API   │  │ • Generate   │
│ • Handle     │  │ • Parse      │  │   filename   │
│   errors     │  │   response   │  │ • Save file  │
│              │  │ • Fallback   │  │              │
└──────┬───────┘  └──────┬───────┘  └──────┬───────┘
       │                 │                 │
       │ Extracted       │ Summary         │ Note path
       │ text            │ text            │
       │                 │                 │
       └────────┬────────┴────────┬────────┘
                │                 │
                ▼                 ▼
        ┌───────────────────────────────┐
        │         utils.py              │
        │                               │
        │  • show_notification()        │
        │  • open_file()                │
        │  • open_folder()              │
        │  • setup_logging()            │
        └───────────────────────────────┘
                │
                │
        ┌───────┴────────┐
        │                │
        ▼                ▼
┌──────────────┐  ┌──────────────┐
│ Notification │  │ File/Folder  │
│ System       │  │ Opening      │
│              │  │              │
│ Desktop      │  │ • notes/     │
│ alert        │  │ • .md file   │
└──────────────┘  └──────────────┘
```

## Component Details

### 1. Entry Point (main.py)

**Responsibilities:**
- Load configuration from .env
- Validate environment variables
- Initialize logging
- Create output directories
- Start the watcher
- Orchestrate the pipeline

**Key Functions:**
```python
load_config()           # Load .env variables
process_screenshot()    # Main pipeline orchestrator
main()                  # Entry point
```

### 2. File Watcher (watcher.py)

**Technology:** watchdog library

**Responsibilities:**
- Monitor screenshot folder
- Detect new files in real-time
- Filter by extension (.png, .jpg, .jpeg)
- Trigger callback with file path

**Event Flow:**
```
File Created → Event Detected → Extension Check → Callback Triggered
```

### 3. OCR Module (ocr.py)

**Technology:** Tesseract OCR + pytesseract

**Responsibilities:**
- Load image files
- Extract text using Tesseract
- Handle errors gracefully
- Return extracted text

**Error Handling:**
- Tesseract not installed → Log error
- Corrupted image → Log error, return empty
- No text found → Log warning, return empty

### 4. Summarizer Module (summarizer.py)

**Technology:** OpenRouter API + requests

**Responsibilities:**
- Build summarization prompt
- Call OpenRouter API
- Parse response
- Implement fallback on failure

**API Configuration:**
- Endpoint: https://openrouter.ai/api/v1/chat/completions
- Model: google/gemma-2-9b-it:free
- Timeout: 30 seconds

**Prompt Strategy:**
```
System: You are a concise AI note-taker
Task: Summarize OCR text into bullet points
Rules: Remove noise, focus on key ideas
```

**Fallback Behavior:**
```
API Success → Return summary
API Failure → Return raw OCR text with note
Timeout     → Return raw OCR text with note
```

### 5. Note Writer Module (note_writer.py)

**Responsibilities:**
- Generate timestamped filename
- Format markdown content
- Save to output folder
- Create directories if needed

**Filename Format:**
```
YYYY-MM-DD_HH-MM-summary.md
Example: 2024-12-06_18-30-summary.md
```

**Markdown Structure:**
```markdown
# Notes from Screenshot — [Formatted Timestamp]

## Extracted Text
[Raw OCR output]

---

## Summary
[LLM summary or fallback]
```

### 6. Utilities Module (utils.py)

**Responsibilities:**
- Desktop notifications (plyer)
- File opening (OS-specific)
- Folder opening (OS-specific)
- Logging setup

**Cross-Platform File Opening:**
```python
Windows → os.startfile()
macOS   → subprocess.run(['open', path])
Linux   → subprocess.run(['xdg-open', path])
```

## Data Flow

```
Screenshot File
    ↓
File Path (string)
    ↓
Image Object (PIL)
    ↓
Extracted Text (string)
    ↓
LLM Prompt (string)
    ↓
API Response (JSON)
    ↓
Summary Text (string)
    ↓
Markdown Content (string)
    ↓
Saved File (path)
    ↓
Notification + File Opening
```

## Error Handling Strategy

### Layer 1: Configuration
```
Missing .env → Exit with error
Missing variables → Exit with error
Invalid paths → Exit with error
```

### Layer 2: File System
```
Folder doesn't exist → Exit with error
Cannot create notes folder → Exit with error
Cannot write file → Log error, continue
```

### Layer 3: Processing
```
OCR fails → Log error, use empty text
API fails → Log error, use fallback
Notification fails → Log warning, continue
File opening fails → Log warning, continue
```

### Layer 4: Runtime
```
Keyboard interrupt → Graceful shutdown
Unexpected error → Log with traceback, continue
```

## Configuration Flow

```
.env file
    ↓
python-dotenv loads variables
    ↓
load_config() validates
    ↓
Config dictionary
    ↓
Passed to process_screenshot()
    ↓
Used by modules as needed
```

## Logging Strategy

**Log Levels:**
- INFO: Normal operations (detection, completion)
- WARNING: Non-critical failures (notifications, file opening)
- ERROR: Critical failures (OCR, API, file writing)

**Log Format:**
```
YYYY-MM-DD HH:MM:SS - LEVEL - Message
```

**Key Log Points:**
1. System startup
2. Configuration loaded
3. Watcher started
4. Screenshot detected
5. OCR complete (with character count)
6. Summary complete
7. Note saved (with path)
8. Errors at any step

## Performance Characteristics

**Latency:**
- File detection: < 2 seconds
- OCR processing: 1-5 seconds
- API call: 2-10 seconds
- File writing: < 1 second
- Total: 5-20 seconds

**Throughput:**
- Sequential processing (one at a time)
- Suitable for typical screenshot workflows
- Can handle bursts (queued by watchdog)

**Resource Usage:**
- CPU: Moderate during OCR
- Memory: Low (< 100MB typical)
- Network: Minimal (only API calls)
- Disk: Minimal (small text files)

## Security Considerations

**API Key Protection:**
- Stored in .env file
- Not committed to git (.gitignore)
- Loaded at runtime only
- Never logged or displayed

**Data Privacy:**
- OCR processing is local (offline)
- Only text sent to API (not images)
- API uses HTTPS
- Notes stored locally

**Input Validation:**
- File extension filtering
- Path validation
- Environment variable validation
- Error handling for malformed data

## Extensibility Points

**Easy to Extend:**

1. **Add more file types:**
   - Edit `IMAGE_EXTENSIONS` in watcher.py

2. **Change LLM model:**
   - Edit `DEFAULT_MODEL` in summarizer.py

3. **Customize prompt:**
   - Edit `build_prompt()` in summarizer.py

4. **Change note format:**
   - Edit `create_markdown_content()` in note_writer.py

5. **Add more notification types:**
   - Extend `show_notification()` in utils.py

6. **Add preprocessing:**
   - Insert step between OCR and summarization

## Testing Strategy

**Unit Testing:**
- Test each module independently
- Mock external dependencies
- Verify error handling

**Integration Testing:**
- Test complete pipeline
- Use sample images
- Verify end-to-end flow

**Manual Testing:**
- Real screenshots
- Various content types
- Cross-platform verification

## Deployment

**Requirements:**
- Python 3.8+
- Tesseract OCR installed
- Internet connection (for API)
- Valid OpenRouter API key

**Installation:**
```bash
pip install -r requirements.txt
cp .env.example .env
# Edit .env
python main.py
```

**Running:**
- Foreground: `python main.py`
- Background: Use system service or screen/tmux

## Monitoring

**Health Checks:**
- Watch terminal logs
- Check notes folder for new files
- Verify notifications appear
- Monitor API usage on OpenRouter dashboard

**Troubleshooting:**
- Check logs for errors
- Verify Tesseract installation
- Test API key validity
- Confirm folder paths

## Future Enhancements

**Potential Improvements:**
1. Async processing for multiple files
2. Web UI for note browsing
3. Database for note storage
4. Full-text search
5. Tag extraction
6. Cloud sync
7. Mobile app integration
8. Custom LLM providers
9. Batch processing mode
10. Configuration UI

---

**Architecture Status:** ✅ Production Ready

This architecture provides a solid foundation for automated screenshot note-taking with clear separation of concerns, robust error handling, and easy extensibility.
