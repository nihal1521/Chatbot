@echo off
REM start_local.cmd - Train and run Rasa assistant locally (Windows cmd.exe)
REM Usage: double-click or run from cmd in the project folder.

:: Change to script directory
cd /d "%~dp0"

:: Activate venv if present
if exist ".\.venv\Scripts\activate" (
    call .\.venv\Scripts\activate
) else (
    echo No virtualenv found at .\.venv - continuing with system Python (recommended to use venv)
)

:: Upgrade pip and install requirements (safe to skip if already installed)
python -m pip install --upgrade pip
if exist requirements.txt (
    pip install -r requirements.txt
)

:: Train the model
echo Training the Rasa model...
set RASA_PROJECT_DIR=%cd%
call rasa train

:: Start action server in a new window
start "Rasa Actions" cmd /k "cd /d %RASA_PROJECT_DIR% && if exist .\.venv\Scripts\activate (call .\.venv\Scripts\activate) && rasa run actions"

:: Start Rasa server in a new window
start "Rasa Server" cmd /k "cd /d %RASA_PROJECT_DIR% && if exist .\.venv\Scripts\activate (call .\.venv\Scripts\activate) && rasa run --enable-api --cors \"*\" --port 5005"

echo Launched Rasa server and action server in separate windows.
echo Use `rasa shell` in this or another terminal to chat locally, or open the `webchat/index.html` (after running a local server) to embed the webchat.
pause
