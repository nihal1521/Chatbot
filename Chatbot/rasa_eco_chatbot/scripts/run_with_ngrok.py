"""
Automates starting ngrok, writing Telegram credentials, and launching Rasa + action servers.

Usage:
  python run_with_ngrok.py [TELEGRAM_TOKEN] [BOT_NAME]

If you omit TELEGRAM_TOKEN the script will only start ngrok and Rasa servers (no Telegram webhook update).

Requirements:
- `ngrok` available on PATH
- `rasa` and `rasa-sdk` available on PATH (or run from your virtualenv)

This script is intended for local testing convenience. It will:
 - start `ngrok http 5005`
 - poll ngrok's local API to get the public HTTPS URL
 - (optional) write `credentials.yml` with the provided Telegram token and webhook URL (backs up original file)
 - start `rasa run actions` and `rasa run --enable-api --cors "*" --port 5005` as subprocesses

Press Ctrl+C to stop all processes.
"""

import subprocess
import sys
import os
import time
import json
import urllib.request
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CREDENTIALS_PATH = ROOT / "credentials.yml"
BACKUP_PATH = ROOT / "credentials.yml.bak"
NGROK_API = "http://127.0.0.1:4040/api/tunnels"


def check_executable(name):
    from shutil import which
    return which(name) is not None


def start_ngrok():
    if not check_executable('ngrok'):
        print('Error: ngrok not found on PATH. Please install ngrok and add it to PATH: https://ngrok.com')
        sys.exit(1)

    print('Starting ngrok on port 5005...')
    ngrok_proc = subprocess.Popen(['ngrok', 'http', '5005'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return ngrok_proc


def get_public_url(timeout=20):
    print('Waiting for ngrok to report a public URL...')
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(NGROK_API, timeout=2) as resp:
                data = json.load(resp)
                for t in data.get('tunnels', []):
                    public_url = t.get('public_url')
                    proto = t.get('proto')
                    if public_url and public_url.startswith('https'):
                        print('Found public URL:', public_url)
                        return public_url
        except Exception:
            pass
        time.sleep(0.5)
    return None


def backup_credentials():
    if CREDENTIALS_PATH.exists():
        shutil.copy2(CREDENTIALS_PATH, BACKUP_PATH)
        print(f'Backed up `{CREDENTIALS_PATH.name}` to `{BACKUP_PATH.name}`')


def write_credentials(telegram_token: str, bot_name: str, webhook_url: str):
    backup_credentials()
    content = []
    content.append('# Credentials for connectors. Managed by scripts/run_with_ngrok.py')
    content.append('')
    content.append('rasa:')
    content.append('  url: "http://localhost:5005/api"')
    content.append('')
    if telegram_token:
        content.append('telegram:')
        content.append(f'  access_token: "{telegram_token}"')
        if bot_name:
            content.append(f'  verify: "{bot_name}"')
        content.append(f'  webhook_url: "{webhook_url}"')
        content.append('')
    content_text = '\n'.join(content) + '\n'
    CREDENTIALS_PATH.write_text(content_text, encoding='utf-8')
    print(f'Wrote `{CREDENTIALS_PATH.name}` (telegram webhook set to {webhook_url})')


def start_rasa_actions():
    print('Starting Rasa action server: `rasa run actions`')
    return subprocess.Popen(['rasa', 'run', 'actions'], cwd=str(ROOT))


def start_rasa_server():
    print('Starting Rasa server: `rasa run --enable-api --cors "*" --port 5005`')
    return subprocess.Popen(['rasa', 'run', '--enable-api', '--cors', '*', '--port', '5005'], cwd=str(ROOT))


def main():
    telegram_token = None
    bot_name = None
    if len(sys.argv) > 1 and sys.argv[1] != '':
        telegram_token = sys.argv[1]
    if len(sys.argv) > 2:
        bot_name = sys.argv[2]

    # Start ngrok
    ngrok_proc = start_ngrok()

    public_url = get_public_url(timeout=30)
    if public_url is None:
        print('Failed to obtain ngrok public URL. Is ngrok running and allowed network access?')
        ngrok_proc.terminate()
        sys.exit(1)

    webhook = f"{public_url}/webhooks/telegram/webhook"

    if telegram_token:
        print('Writing Telegram credentials to `credentials.yml`...')
        write_credentials(telegram_token, bot_name, webhook)
    else:
        print('No Telegram token provided — skipping credentials.yml update.')

    # Start servers
    actions_proc = start_rasa_actions()
    server_proc = start_rasa_server()

    print('\nAll processes started. Rasa server should be reachable at:', public_url)
    print('Telegram webhook URL (if set):', webhook)
    print('\nTo stop everything: Press Ctrl+C in this terminal.')

    try:
        # Tail processes and wait until interrupted
        while True:
            time.sleep(1)
            # Optionally, we could poll processes and restart on failure. For now, just keep running.
    except KeyboardInterrupt:
        print('\nStopping processes...')
        for p in (server_proc, actions_proc, ngrok_proc):
            try:
                p.terminate()
            except Exception:
                pass
        print('Stopped.')


if __name__ == '__main__':
    main()
