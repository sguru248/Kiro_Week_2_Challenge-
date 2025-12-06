#!/usr/bin/env python3
"""
Setup Verification Script
Checks if all prerequisites are installed and configured correctly.
"""

import sys
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is 3.8 or higher."""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print("✅ Python version:", f"{version.major}.{version.minor}.{version.micro}")
        return True
    else:
        print("❌ Python 3.8+ required. Current:", f"{version.major}.{version.minor}.{version.micro}")
        return False

def check_langchain():
    """Check if LangChain is installed."""
    try:
        import langchain
        import langchain_openai
        print(f"✅ LangChain installed (vision analysis enabled)")
        return True
    except ImportError:
        print("❌ LangChain not installed")
        print("   Run: pip install -r requirements.txt")
        return False

def check_dependencies():
    """Check if Python dependencies are installed."""
    required = ['watchdog', 'PIL', 'dotenv', 'plyer', 'langchain', 'langchain_openai']
    missing = []
    
    for package in required:
        try:
            if package == 'PIL':
                __import__('PIL')
            elif package == 'dotenv':
                __import__('dotenv')
            else:
                __import__(package)
            print(f"✅ {package} installed")
        except ImportError:
            print(f"❌ {package} not installed")
            missing.append(package)
    
    if missing:
        print("\n⚠️  Install missing packages:")
        print("   pip install -r requirements.txt")
        return False
    return True

def check_env_file():
    """Check if .env file exists and has required variables."""
    env_path = Path('.env')
    
    if not env_path.exists():
        print("❌ .env file not found")
        print("   Copy .env.example to .env and configure it")
        return False
    
    print("✅ .env file exists")
    
    # Check for required variables
    from dotenv import load_dotenv
    load_dotenv()
    
    required_vars = ['OPENROUTER_KEY', 'SCREENSHOT_FOLDER_PATH', 'OUTPUT_NOTES_PATH']
    missing = []
    
    for var in required_vars:
        value = os.getenv(var)
        if not value or value == 'your_api_key_here' or value == '/path/to/your/screenshots':
            print(f"⚠️  {var} not configured")
            missing.append(var)
        else:
            print(f"✅ {var} configured")
    
    if missing:
        print("\n⚠️  Configure missing variables in .env file")
        return False
    return True

def check_screenshot_folder():
    """Check if screenshot folder exists."""
    from dotenv import load_dotenv
    load_dotenv()
    
    folder = os.getenv('SCREENSHOT_FOLDER_PATH')
    if not folder:
        return False
    
    folder_path = Path(folder)
    if folder_path.exists():
        print(f"✅ Screenshot folder exists: {folder_path}")
        return True
    else:
        print(f"❌ Screenshot folder not found: {folder_path}")
        print("   Update SCREENSHOT_FOLDER_PATH in .env")
        return False

def check_notes_folder():
    """Check if notes folder exists or can be created."""
    from dotenv import load_dotenv
    load_dotenv()
    
    folder = os.getenv('OUTPUT_NOTES_PATH', './notes')
    folder_path = Path(folder)
    
    try:
        folder_path.mkdir(parents=True, exist_ok=True)
        print(f"✅ Notes folder ready: {folder_path}")
        return True
    except Exception as e:
        print(f"❌ Cannot create notes folder: {e}")
        return False

def main():
    """Run all verification checks."""
    print("=" * 60)
    print("Screenshot Note Automation - Setup Verification")
    print("=" * 60)
    print()
    
    checks = [
        ("Python Version", check_python_version),
        ("LangChain (Vision)", check_langchain),
        ("Python Dependencies", check_dependencies),
        ("Environment File", check_env_file),
        ("Screenshot Folder", check_screenshot_folder),
        ("Notes Folder", check_notes_folder),
    ]
    
    results = []
    for name, check_func in checks:
        print(f"\n--- Checking {name} ---")
        try:
            result = check_func()
            results.append(result)
        except Exception as e:
            print(f"❌ Error during check: {e}")
            results.append(False)
    
    print("\n" + "=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    print(f"\nPassed: {passed}/{total} checks")
    
    if all(results):
        print("\n✅ All checks passed! You're ready to run the tool.")
        print("\nStart the tool with:")
        print("   python main.py")
        return 0
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nQuick fixes:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Configure .env: Copy .env.example and edit")
        print("3. Get OpenRouter API key: https://openrouter.ai/")
        return 1

if __name__ == "__main__":
    sys.exit(main())
