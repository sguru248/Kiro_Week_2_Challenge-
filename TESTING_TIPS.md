# 🧪 Testing Tips

## Best Screenshots for OCR

Tesseract OCR works best with:

### ✅ Good Screenshots
- **Clear text** with good contrast
- **Black text on white background** (or vice versa)
- **Horizontal text** (not rotated)
- **Standard fonts** (Arial, Times New Roman, etc.)
- **High resolution** images
- **Code snippets** with clear syntax
- **Documentation pages**
- **Error messages**
- **Social media posts** with text

### ❌ Challenging Screenshots
- Handwritten text
- Stylized or decorative fonts
- Text on busy backgrounds
- Very small text (< 10pt)
- Rotated or skewed text
- Low contrast (gray on gray)
- Blurry or low-resolution images

## Testing the Tool

### Quick Test
1. Take a screenshot of this document
2. Watch the terminal for processing
3. Check the generated note in `notes/` folder

### Test Cases to Try

**1. Code Snippet**
- Screenshot some Python code
- Verify OCR captures the syntax correctly
- Check if summary identifies the code purpose

**2. Documentation**
- Screenshot a README or docs page
- Verify key points are extracted
- Check if summary is concise

**3. Error Message**
- Screenshot an error dialog
- Verify error text is captured
- Check if summary explains the issue

**4. Social Media Post**
- Screenshot a tweet or post
- Verify text is extracted
- Check if summary captures main idea

**5. Empty/Minimal Text**
- Screenshot with little or no text
- Verify tool handles gracefully
- Check fallback behavior

## Monitoring Performance

Watch the terminal logs:

```
2024-12-06 18:30:15 - INFO - Screenshot detected: screenshot.png
2024-12-06 18:30:17 - INFO - OCR complete: 245 characters extracted
2024-12-06 18:30:22 - INFO - Summary complete
2024-12-06 18:30:22 - INFO - Note saved: notes/2024-12-06_18-30-summary.md
```

**Typical timings:**
- Detection: < 1 second
- OCR: 1-5 seconds
- Summarization: 2-10 seconds
- Total: 5-20 seconds

## Troubleshooting Test Results

### No text extracted
- Check image quality
- Verify Tesseract is working: `tesseract --version`
- Try a simpler screenshot (black text on white)

### Poor OCR quality
- Increase screenshot resolution
- Improve contrast
- Use clearer fonts
- Ensure text is horizontal

### Summary doesn't make sense
- OCR might have errors
- Try clearer screenshots
- Check the "Extracted Text" section in the note
- LLM does its best with noisy OCR output

### Processing takes too long
- Large images take longer for OCR
- Complex text takes longer to summarize
- Check your internet connection (for LLM API)
- Normal range is 5-20 seconds

## Advanced Testing

### Test Error Handling

**1. Corrupted Image**
- Create an invalid image file
- Verify tool logs error and continues

**2. Missing API Key**
- Temporarily remove API key from .env
- Verify tool uses fallback (raw OCR text)

**3. Network Issues**
- Disconnect internet
- Verify fallback behavior works

**4. Rapid Screenshots**
- Take multiple screenshots quickly
- Verify all are processed
- Check for any race conditions

### Test Cross-Platform

If you have multiple systems:
- Test on Windows, macOS, and Linux
- Verify notifications work
- Verify file opening works
- Check path handling

## Performance Optimization

### For Faster Processing
- Use smaller screenshots
- Crop to text area only
- Use high-contrast images
- Consider local LLM for faster summarization

### For Better Quality
- Use higher resolution screenshots
- Ensure good lighting/contrast
- Use standard fonts
- Keep text horizontal

## Getting Help

If tests fail:
1. Check the terminal logs
2. Review TROUBLESHOOTING section in README.md
3. Verify all prerequisites are installed
4. Test with simple screenshots first
5. Check .env configuration

## Success Criteria

Your tool is working correctly if:
- ✅ Screenshots are detected within 2 seconds
- ✅ OCR extracts readable text
- ✅ Summaries are generated (or fallback works)
- ✅ Notes are created in correct format
- ✅ Notifications appear
- ✅ Files open automatically
- ✅ Tool continues running after each screenshot

Happy testing! 🎉
