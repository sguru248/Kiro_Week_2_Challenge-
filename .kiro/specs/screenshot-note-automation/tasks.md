# Implementation Plan

- [x] 1. Set up project structure and configuration


  - Create directory structure: main.py, watcher.py, ocr.py, summarizer.py, note_writer.py, utils.py
  - Create .env.example with all required environment variables
  - Create requirements.txt with all dependencies
  - Create empty notes/ directory
  - _Requirements: 9.1, 9.2, 9.3, 9.4, 9.5, 9.6, 10.1, 10.3, 10.5_

- [x] 2. Implement configuration loading and validation

  - Write load_config() function in main.py to read .env file using python-dotenv
  - Validate presence of OPENROUTER_KEY, SCREENSHOT_FOLDER_PATH, OUTPUT_NOTES_PATH
  - Implement graceful error handling for missing variables with clear error messages
  - _Requirements: 7.1, 7.2, 7.3, 7.4, 7.5_

- [ ]* 2.1 Write property test for missing configuration handling
  - **Property 10: Missing configuration handling**
  - **Validates: Requirements 7.5**

- [x] 3. Implement OCR text extraction module

  - Create ocr.py with extract_text(image_path: str) -> str function
  - Use pytesseract to extract text from images
  - Handle errors gracefully (corrupted images, missing files, Tesseract not installed)
  - Return empty string for empty OCR results
  - Add logging for OCR completion and errors
  - _Requirements: 2.1, 2.2, 2.3, 2.4_

- [ ]* 3.1 Write property test for OCR error resilience
  - **Property 3: OCR error resilience**
  - **Validates: Requirements 2.3**

- [x] 4. Implement LLM summarization module

  - Create summarizer.py with summarize_text(text: str, api_key: str) -> str function
  - Implement build_prompt(text: str) function with concise note-taking instructions
  - Make API request to OpenRouter (https://openrouter.ai/api/v1/chat/completions)
  - Use google/gemma-2-9b-it:free as default model
  - Implement 30-second timeout and fallback to raw text on failure
  - Add logging for summary completion and API errors
  - _Requirements: 3.1, 3.2, 3.3, 3.4, 3.5_

- [ ]* 4.1 Write property test for LLM fallback behavior
  - **Property 4: LLM fallback behavior**
  - **Validates: Requirements 3.5**

- [x] 5. Implement markdown note generation module

  - Create note_writer.py with generate_filename() -> str function
  - Implement filename format: YYYY-MM-DD_HH-MM-summary.md using datetime
  - Create create_markdown_content(extracted_text: str, summary: str, timestamp: str) -> str function
  - Format markdown with heading, Extracted Text section, and Summary section
  - Implement save_note(content: str, output_folder: str) -> str function
  - Ensure notes folder exists (create if needed)
  - Add logging for note saving
  - _Requirements: 4.1, 4.2, 4.3, 4.4, 4.5, 4.6_

- [ ]* 5.1 Write property test for filename format compliance
  - **Property 5: Filename format compliance**
  - **Validates: Requirements 4.1**

- [ ]* 5.2 Write property test for markdown structure completeness
  - **Property 6: Markdown structure completeness**
  - **Validates: Requirements 4.2, 4.3, 4.4**

- [ ]* 5.3 Write property test for output location correctness
  - **Property 7: Output location correctness**
  - **Validates: Requirements 4.5**

- [x] 6. Implement utility functions

  - Create utils.py with setup_logging() function
  - Implement show_notification(title: str, message: str) using plyer
  - Handle notification failures gracefully with warning logs
  - Implement open_file(file_path: str) with OS detection (Windows/macOS/Linux)
  - Implement open_folder(folder_path: str) with OS detection
  - Handle file/folder opening failures gracefully with warning logs
  - _Requirements: 5.1, 5.2, 5.3, 6.1, 6.2, 6.3, 8.5_

- [ ]* 6.1 Write property test for notification resilience
  - **Property 8: Notification resilience**
  - **Validates: Requirements 5.3**

- [ ]* 6.2 Write property test for file opening resilience
  - **Property 9: File opening resilience**
  - **Validates: Requirements 6.3**

- [x] 7. Implement file system watcher

  - Create watcher.py with ScreenshotHandler class extending FileSystemEventHandler
  - Implement on_created() method to filter for .png, .jpg, .jpeg files
  - Ignore non-image files
  - Add logging for detected screenshots with filename
  - Implement start_watching(folder_path: str, callback: Callable) function
  - Ensure detection happens within 2 seconds
  - _Requirements: 1.1, 1.2, 1.3, 1.4, 1.5_

- [ ]* 7.1 Write property test for image file detection
  - **Property 1: Image file detection**
  - **Validates: Requirements 1.1, 1.2, 1.3**

- [ ]* 7.2 Write property test for non-image file filtering
  - **Property 2: Non-image file filtering**
  - **Validates: Requirements 1.5**

- [x] 8. Implement main orchestration logic

  - Create process_screenshot(file_path: str, config: dict) function in main.py
  - Orchestrate pipeline: OCR → Summarization → Note Writing → Notification → File Opening
  - Pass extracted text from OCR to summarizer
  - Pass OCR text and summary to note writer
  - Trigger notification after successful note creation
  - Open notes folder and created file
  - Add comprehensive error handling at each step
  - _Requirements: 2.5, 5.1, 6.1, 6.2_

- [ ]* 8.1 Write property test for pipeline data flow
  - **Property 11: Pipeline data flow**
  - **Validates: Requirements 2.5, 4.3, 4.4**

- [x] 9. Implement main entry point

  - Create main() function in main.py
  - Load and validate configuration
  - Set up logging
  - Validate screenshot folder exists
  - Create notes folder if it doesn't exist
  - Start the file watcher with process_screenshot as callback
  - Add startup logging messages
  - Keep process running indefinitely
  - _Requirements: 7.1, 7.2, 7.3, 7.4, 7.5_

- [x] 10. Create documentation


  - Write README.md with project overview, features, and workflow diagram
  - Add installation instructions for Python dependencies (pip install -r requirements.txt)
  - Add Tesseract installation instructions for Windows, macOS, and Linux
  - Document .env configuration with examples
  - Add usage instructions (how to run the tool)
  - Include troubleshooting section for common issues
  - _Requirements: 10.2, 10.4_

- [x] 11. Checkpoint - Ensure all tests pass


  - Ensure all tests pass, ask the user if questions arise.
