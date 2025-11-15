@echo off
REM Wrapper to run the automation script on Windows (cmd.exe)
REM Usage: start_rasa_with_ngrok.cmd [TELEGRAM_TOKEN] [BOT_NAME]

:: Activate virtualenv if present
if exist ".\.venv\Scripts\activate" (
    call .\.venv\Scripts\activate
)

:: Pass args to Python script
python "%~dp0scripts\run_with_ngrok.py" %1 %2

pause
