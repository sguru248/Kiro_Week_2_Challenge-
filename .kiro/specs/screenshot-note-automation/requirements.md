# Requirements Document

## Introduction

The Screenshot Note Automation System is a Python-based tool that automatically monitors a designated folder for new screenshot images, extracts text using OCR, generates AI-powered summaries via an LLM API, and creates organized markdown notes with desktop notifications and automatic file opening.

## Glossary

- **System**: The Screenshot Note Automation System
- **Screenshot Folder**: The user-configured directory where screenshots are saved
- **Notes Folder**: The output directory where generated markdown files are stored
- **OCR Engine**: Tesseract OCR software for offline text extraction
- **LLM Service**: OpenRouter API service for text summarization
- **Markdown Note**: A timestamped .md file containing extracted text and summary
- **Folder Watcher**: The watchdog-based file system monitoring component
- **Desktop Notification**: A system notification displayed to the user

## Requirements

### Requirement 1

**User Story:** As a user, I want the system to automatically detect new screenshots in my designated folder, so that I don't have to manually trigger the processing workflow.

#### Acceptance Criteria

1. WHEN a new .png file is created in the Screenshot Folder, THE System SHALL detect the file within 2 seconds
2. WHEN a new .jpg file is created in the Screenshot Folder, THE System SHALL detect the file within 2 seconds
3. WHEN a new .jpeg file is created in the Screenshot Folder, THE System SHALL detect the file within 2 seconds
4. WHEN the System detects a new image file, THE System SHALL log "Screenshot detected" with the filename to the terminal
5. WHEN non-image files are created in the Screenshot Folder, THE System SHALL ignore those files

### Requirement 2

**User Story:** As a user, I want the system to extract text from screenshots using offline OCR, so that my data remains private and the tool works without internet connectivity for this step.

#### Acceptance Criteria

1. WHEN the System processes a screenshot file, THE System SHALL use Tesseract OCR via pytesseract library to extract text
2. WHEN OCR extraction completes, THE System SHALL log "OCR complete" with character count to the terminal
3. WHEN OCR extraction fails, THE System SHALL log the error and continue monitoring without crashing
4. WHEN the extracted text is empty, THE System SHALL handle it gracefully and proceed with empty content
5. WHEN OCR processing completes, THE System SHALL pass the extracted text to the summarization component

### Requirement 3

**User Story:** As a user, I want the system to generate concise summaries of extracted text using an LLM, so that I can quickly understand the key points without reading raw OCR output.

#### Acceptance Criteria

1. WHEN the System sends text to the LLM Service, THE System SHALL use the OpenRouter API with the API key from environment variables
2. WHEN the System requests summarization, THE System SHALL use a free model such as google/gemma-2-9b-it or mistralai/mistral-7b-instruct
3. WHEN the System constructs the LLM prompt, THE System SHALL instruct the model to produce short bullet points, remove noise, and focus on key ideas
4. WHEN the LLM Service returns a summary, THE System SHALL log "Summary complete" to the terminal
5. WHEN the LLM Service fails or times out, THE System SHALL log the error and use the raw OCR text as fallback content

### Requirement 4

**User Story:** As a user, I want generated notes saved as markdown files with timestamps, so that I can easily organize and reference my notes chronologically.

#### Acceptance Criteria

1. WHEN the System creates a markdown note, THE System SHALL name the file using format YYYY-MM-DD_HH-MM-summary.md
2. WHEN the System writes markdown content, THE System SHALL include a heading with timestamp
3. WHEN the System writes markdown content, THE System SHALL include a section titled "Extracted Text" containing the raw OCR output
4. WHEN the System writes markdown content, THE System SHALL include a section titled "Summary" containing the LLM-generated summary
5. WHEN the System saves the markdown file, THE System SHALL store it in the Notes Folder specified in environment variables
6. WHEN the System saves the markdown file, THE System SHALL log "Note saved" with the filename to the terminal

### Requirement 5

**User Story:** As a user, I want to receive desktop notifications when notes are created, so that I'm immediately aware when processing completes.

#### Acceptance Criteria

1. WHEN the System successfully creates a markdown note, THE System SHALL display a desktop notification
2. WHEN the System displays a notification, THE System SHALL include the message "Screenshot summarized successfully!" or similar confirmation
3. WHEN the notification system is unavailable, THE System SHALL log a warning and continue operation
4. WHEN the System displays a notification, THE System SHALL use a cross-platform notification library such as plyer

### Requirement 6

**User Story:** As a user, I want the notes folder and newly created note to open automatically, so that I can immediately review the generated content.

#### Acceptance Criteria

1. WHEN the System completes note creation, THE System SHALL open the Notes Folder in the default file explorer
2. WHEN the System completes note creation, THE System SHALL open the newly created markdown file in the default markdown editor
3. WHEN file opening fails, THE System SHALL log the error and continue monitoring without crashing
4. WHEN the System opens files, THE System SHALL use cross-platform compatible methods

### Requirement 7

**User Story:** As a user, I want all sensitive configuration stored in environment variables, so that I can easily configure the system and keep credentials secure.

#### Acceptance Criteria

1. WHEN the System starts, THE System SHALL load configuration from a .env file using python-dotenv
2. WHEN the System reads configuration, THE System SHALL retrieve OPENROUTER_KEY from environment variables
3. WHEN the System reads configuration, THE System SHALL retrieve SCREENSHOT_FOLDER_PATH from environment variables
4. WHEN the System reads configuration, THE System SHALL retrieve OUTPUT_NOTES_PATH from environment variables
5. WHEN required environment variables are missing, THE System SHALL log an error message and exit gracefully

### Requirement 8

**User Story:** As a user, I want the system to work across different operating systems, so that I can use it on Windows, macOS, or Linux without modification.

#### Acceptance Criteria

1. WHEN the System runs on Windows, THE System SHALL function correctly with all features operational
2. WHEN the System runs on macOS, THE System SHALL function correctly with all features operational
3. WHEN the System runs on Linux, THE System SHALL function correctly with all features operational
4. WHEN the System uses file paths, THE System SHALL use os.path or pathlib for cross-platform compatibility
5. WHEN the System opens files or folders, THE System SHALL detect the operating system and use appropriate commands

### Requirement 9

**User Story:** As a developer, I want the codebase organized into separate modules, so that the code is maintainable and each component has a single responsibility.

#### Acceptance Criteria

1. WHEN the codebase is structured, THE System SHALL include a watcher.py module for file system monitoring
2. WHEN the codebase is structured, THE System SHALL include an ocr.py module for text extraction
3. WHEN the codebase is structured, THE System SHALL include a summarizer.py module for LLM interaction
4. WHEN the codebase is structured, THE System SHALL include a note_writer.py module for markdown generation
5. WHEN the codebase is structured, THE System SHALL include a utils.py module for shared utilities
6. WHEN the codebase is structured, THE System SHALL include a main.py entry point that coordinates all modules

### Requirement 10

**User Story:** As a user, I want clear documentation and setup instructions, so that I can easily install dependencies and configure the system.

#### Acceptance Criteria

1. WHEN the project is delivered, THE System SHALL include a requirements.txt file listing all Python dependencies
2. WHEN the project is delivered, THE System SHALL include a README.md file with installation and usage instructions
3. WHEN the project is delivered, THE System SHALL include a .env.example file showing required environment variables
4. WHEN the README is written, THE System SHALL include instructions for installing Tesseract OCR on different operating systems
5. WHEN the requirements.txt is created, THE System SHALL include watchdog, pytesseract, python-dotenv, requests, plyer, and Pillow
