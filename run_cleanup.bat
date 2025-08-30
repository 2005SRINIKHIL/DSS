@echo off
echo.
echo 🗂️ Project Cleanup Script
echo ========================
echo.
echo This will remove unnecessary files after AI integration:
echo   - Old ai_email_assistant folder (~50-100MB)
echo   - Old chat_interface.html file
echo   - Empty static folders
echo   - Cleanup scripts
echo.
pause

python cleanup_old_files.py

echo.
echo Press any key to exit...
pause >nul
