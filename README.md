# 📸 Screenshot Note Automation (Vision AI Edition)

Automatically convert every screenshot you take into summarized notes using **LLM Vision AI** - No OCR needed!

## 🎯 Purpose

This tool watches your screenshots folder and automatically:
1. Detects new screenshot images (.png, .jpg, .jpeg)
2. **Analyzes images directly with Vision LLM** (sees and understands the image)
3. Extracts all visible text from the screenshot
4. Generates concise AI summaries
5. Creates organized markdown notes with timestamps
6. Shows desktop notifications
7. Opens the note and folder automatically

## ✨ Key Features

- **🤖 Vision AI Analysis**: Uses LangChain + OpenRouter vision models - no OCR installation needed!
- **🔍 Automatic Detection**: Watches your screenshots folder in real-time
- **📝 Smart Extraction**: LLM can see and read text, code, diagrams, UI elements
- **💡 Intelligent Summaries**: Concise bullet-point summaries of key information
- **📄 Markdown Notes**: Clean, timestamped notes saved automatically
- **🔔 Notifications**: Desktop alerts when notes are created
- **🚀 Auto-Open**: Instantly view your notes and folder
- **🌍 Cross-Platform**: Works on Windows, macOS, and Linux
- **⚙️ Simple Setup**: Just Python + API key, no OCR software needed!

## 🆕 What's New - Vision AI Upgrade

**Previous version:** Used Tesseract OCR (required installation)  
**New version:** Uses LLM Vision API (no installation, better accuracy!)

**Benefits:**
- ✅ No Tesseract installation required
- ✅ Better text recognition (handles fonts, handwriting, complex layouts)
- ✅ Understands context (code, diagrams, UI elements)
- ✅ Works with any image content
- ✅ Simpler setup process

## 📂 Workflow

```
Take Screenshot
       ↓
Folder Watcher detects new .png/.jpg file
       ↓
Vision LLM analyzes image (sees everything!)
       ↓
Extracts all visible text + generates summary
       ↓
Creates Markdown note with timestamp
       ↓
Saves to notes/ folder
       ↓
Shows desktop notification
       ↓
Auto-opens notes folder + new note
```

## 🛠️ Installation

### Prerequisites

1. **Python 3.8 or higher**
   - Download from [python.org](https://www.python.org/downloads/)

2. **OpenRouter API Key** (Free tier available!)
   - Sign up at [openrouter.ai](https://openrouter.ai/)
   - Get your free API key from the dashboard
   - Free models available: `google/gemini-2.0-flash-exp:free`

### Setup Steps

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   - Copy `.env.example` to `.env`:
     ```bash
     cp .env.example .env
     ```
   
   - Edit `.env` and fill in your details:
     ```env
     OPENROUTER_KEY=your_actual_api_key_here
     SCREENSHOT_FOLDER_PATH=C:/Users/YourName/Pictures/Screenshots
     OUTPUT_NOTES_PATH=./notes
     ```

   **Finding your screenshots folder:**
   - **Windows**: Usually `C:\Users\YourName\Pictures\Screenshots`
   - **macOS**: Usually `/Users/YourName/Desktop` or configure in System Preferences
   - **Linux**: Usually `/home/yourname/Pictures` or `~/Pictures/Screenshots`

3. **Verify setup (optional but recommended):**
   ```bash
   python verify_setup.py
   ```

## 🚀 Usage

1. **Start the automation tool:**
   ```bash
   python main.py
   ```

2. **You should see:**
   ```
   2024-12-06 18:30:00 - INFO - Starting Screenshot Note Automation System...
   2024-12-06 18:30:00 - INFO - Notes will be saved to: E:\path\to\notes
   2024-12-06 18:30:00 - INFO - Watching for screenshots in: C:\Users\YourName\Pictures\Screenshots
   2024-12-06 18:30:00 - INFO - Press Ctrl+C to stop...
   ```

3. **Take a screenshot** (or copy an image to your screenshots folder)

4. **Watch the magic happen:**
   - Vision AI analyzes the image
   - Extracts text and generates summary
   - Note is created
   - Notification appears
   - Folder and note open automatically

5. **Stop the tool:**
   - Press `Ctrl+C` in the terminal

## 📝 Note Format

Generated notes follow this structure:

```markdown
# Notes from Screenshot — December 06, 2024 at 06:30 PM

## Extracted Text

[All visible text from the screenshot]

---

## Summary

• Key point 1
• Key point 2
• Key point 3
```

Filename format: `YYYY-MM-DD_HH-MM-summary.md`

Example: `2024-12-06_18-30-summary.md`

## 📁 Project Structure

```
screenshot-notes/
├── main.py              # Entry point and orchestration
├── watcher.py           # File system monitoring
├── vision_analyzer.py   # Vision LLM analysis (NEW!)
├── note_writer.py       # Markdown generation
├── utils.py             # Notifications and file opening
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── .env                # Your configuration (create this)
├── README.md           # This file
└── notes/              # Generated notes (auto-created)
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENROUTER_KEY` | Your OpenRouter API key | `sk-or-v1-...` |
| `SCREENSHOT_FOLDER_PATH` | Folder to watch for screenshots | `C:/Users/You/Pictures/Screenshots` |
| `OUTPUT_NOTES_PATH` | Where to save notes | `./notes` |

### Supported Image Formats

- `.png`
- `.jpg`
- `.jpeg`

### Vision LLM Model

Default: `google/gemini-2.0-flash-exp:free` (free tier with vision)

Alternative free models with vision:
- `google/gemini-flash-1.5:free`
- Other vision-capable models on OpenRouter

To change the model, edit `DEFAULT_MODEL` in `vision_analyzer.py`.

## 🐛 Troubleshooting

### "Missing required environment variables" error

**Solution:**
- Ensure `.env` file exists (copy from `.env.example`)
- Check all three variables are set: `OPENROUTER_KEY`, `SCREENSHOT_FOLDER_PATH`, `OUTPUT_NOTES_PATH`

### "Screenshot folder does not exist" error

**Solution:**
- Verify the path in `.env` is correct
- Use absolute paths for clarity
- On Windows, use forward slashes: `C:/Users/...` or escape backslashes: `C:\\Users\\...`

### OpenRouter API errors

**Solution:**
- Verify your API key is correct
- Check your internet connection
- Verify you have API credits (free tier available)
- Check OpenRouter status: https://openrouter.ai/status

### "Module not found" errors

**Solution:**
```bash
pip install -r requirements.txt
```

### Notifications not showing

**Solution:**
- This is non-critical; the tool will continue working
- On Linux, ensure notification daemon is running
- Check system notification settings

### Files not opening automatically

**Solution:**
- This is non-critical; you can manually open the notes folder
- Verify default applications are set for .md files
- Check file explorer permissions

## 🎨 Customization

### Change the Vision Model

Edit `vision_analyzer.py`:
```python
llm = ChatOpenAI(
    model="google/gemini-flash-1.5:free",  # Change this
    openai_api_key=api_key,
    openai_api_base="https://openrouter.ai/api/v1",
)
```

### Change the Analysis Prompt

Edit the `prompt` variable in `vision_analyzer.py`:
```python
prompt = """Your custom prompt here..."""
```

### Change Note Format

Edit `note_writer.py`:
```python
def create_markdown_content(extracted_text, summary, timestamp):
    # Customize your format here
```

### Add More File Types

Edit `watcher.py`:
```python
IMAGE_EXTENSIONS = {'.png', '.jpg', '.jpeg', '.gif', '.bmp'}
```

## 📊 Performance

- **File Detection**: < 2 seconds
- **Vision Analysis**: 3-8 seconds (depends on image complexity)
- **Total Pipeline**: 5-15 seconds per screenshot

## 🔒 Security & Privacy

- **API key security**: Store in `.env` file (never commit to git)
- **Data privacy**: Images are sent to OpenRouter API for analysis
- **HTTPS**: All API communication is encrypted
- **Local storage**: Notes are stored locally on your machine

## 📦 Dependencies

- `watchdog` - File system monitoring
- `Pillow` - Image processing
- `python-dotenv` - Environment variable loading
- `plyer` - Cross-platform notifications
- `langchain` - LLM framework
- `langchain-openai` - OpenRouter integration
- `langchain-core` - Core LangChain functionality

## 💡 Tips

- **Test with different content**: Code, documents, diagrams, UI screenshots
- **Organize notes**: Notes are timestamped for easy searching
- **Backup regularly**: Consider syncing the notes folder to cloud storage
- **Monitor logs**: Keep the terminal visible to see processing status
- **API limits**: Free tier has rate limits; upgrade if needed

## 🆘 Support

If you encounter issues:
1. Run `python verify_setup.py` to check your setup
2. Check the troubleshooting section above
3. Review the logs in the terminal
4. Verify all prerequisites are installed
5. Check your .env configuration

## 🎉 What Can You Capture?

Perfect for:
- 📝 Code snippets
- 📄 Documentation pages
- 💬 Chat conversations
- 🐛 Error messages
- 📊 Diagrams and charts
- 🎨 UI designs
- 📱 Social media posts
- 📚 Research materials
- 🖥️ Terminal output
- And much more!

## 🚀 Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Verify setup
python verify_setup.py

# Run the tool
python main.py

# Windows quick launch
run.bat

# macOS/Linux quick launch
./run.sh
```

## 📜 License

This project is open source and available for personal and commercial use.

---

**Enjoy automatic note-taking from your screenshots with AI vision!** 📸🤖✨
