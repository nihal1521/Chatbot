# Rasa EcoBot (Eco-Friendly Lifestyle Tips)

This is a minimal Rasa chatbot that answers eco-friendly lifestyle questions and provides a randomized daily eco tip.

Files added:
- `config.yml` – Rasa pipeline & policies
- `domain.yml` – intents, responses, and `action_daily_tip`
- `data/nlu.yml` – NLU training data for intents
- `data/rules.yml` – rules mapping intents to replies
- `actions/actions.py` – custom action to return a random eco tip
- `credentials.yml`, `endpoints.yml` – connector and action endpoint configs
- `requirements.txt` – Python dependencies

Quick start (Windows, `cmd.exe`):

1. Create a virtual environment and activate it
```
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies
```
pip install --upgrade pip
pip install -r requirements.txt
```

3. Train the assistant
```
rasa train
```

4. Start the action server (separate terminal)
```
.\.venv\Scripts\activate
python -m actions.actions
```
Note: Rasa's action server is usually started via `rasa run actions` which will import `actions/actions.py`.

5. Run the Rasa server with API enabled
```
rasa run --enable-api
```

6. Talk to the bot using Rasa shell
```
rasa shell
```

Deploying to Telegram:
- Create a Telegram bot with BotFather and get the `access_token`.
- Add credentials to `credentials.yml` under `telegram:` (see `credentials.yml` file comments).
- Use a public webhook URL (ngrok or a hosted server) and set `webhook_url`.
- Start Rasa with `rasa run --enable-api` and `rasa run actions`.

Embedding on a website:
- Run Rasa on a public host or proxy it behind a server and enable CORS.
- Use a webchat widget (e.g., `rasa-webchat` or `Botfront/webchat`) and point it at your Rasa server.

Prompts & usage ideas:
- "Give me a daily eco tip"
- "How do I recycle plastic bottles?"
- "How can I save water at home?"
- "How can I reduce energy use?"

Next steps you might want me to do:
- Add more training examples and entity extraction (e.g., materials to recycle)
- Create a lightweight web page with `rasa-webchat` embedded
- Configure and test Telegram webhook with ngrok

