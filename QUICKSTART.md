# 🚀 Quick Start Guide

Get up and running in 5 minutes!

## Step 1: Install Tesseract OCR

### Windows
1. Download: https://github.com/UB-Mannheim/tesseract/wiki
2. Run installer (tesseract-ocr-w64-setup-5.3.3.exe)
3. Use default installation path

### macOS
```bash
brew install tesseract
```

### Linux
```bash
sudo apt install tesseract-ocr
```

## Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

## Step 3: Get OpenRouter API Key

1. Go to https://openrouter.ai/
2. Sign up (free)
3. Get your API key from dashboard

## Step 4: Configure .env File

1. Copy the example:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` with your details:
   ```env
   OPENROUTER_KEY=sk-or-v1-your-actual-key-here
   SCREENSHOT_FOLDER_PATH=C:/Users/YourName/Pictures/Screenshots
   OUTPUT_NOTES_PATH=./notes
   ```

   **Find your screenshots folder:**
   - Windows: `C:\Users\YourName\Pictures\Screenshots`
   - macOS: `/Users/YourName/Desktop` (or check System Preferences)
   - Linux: `/home/yourname/Pictures/Screenshots`

## Step 5: Run the Tool

```bash
python main.py
```

You should see:
```
2024-12-06 18:30:00 - INFO - Starting Screenshot Note Automation System...
2024-12-06 18:30:00 - INFO - Watching for screenshots in: ...
2024-12-06 18:30:00 - INFO - Press Ctrl+C to stop...
```

## Step 6: Test It!

1. Take a screenshot (or copy an image to your screenshots folder)
2. Watch the terminal for processing logs
3. A notification will appear
4. Your note will open automatically!

## 🎉 Done!

Your notes are saved in the `notes/` folder with format: `YYYY-MM-DD_HH-MM-summary.md`

## ⚠️ Troubleshooting

**"Tesseract not found"**
- Windows: Add to PATH or edit `ocr.py` line 10:
  ```python
  pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
  ```

**"Missing environment variables"**
- Make sure `.env` file exists (not `.env.example`)
- Check all three variables are filled in

**"Screenshot folder does not exist"**
- Verify the path in `.env` is correct
- Use forward slashes on Windows: `C:/Users/...`

## 📖 Full Documentation

See [README.md](README.md) for complete documentation.
