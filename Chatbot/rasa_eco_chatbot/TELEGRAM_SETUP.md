# Telegram Bot Setup (ngrok + Rasa)

This guide walks you through connecting your Rasa assistant to Telegram using ngrok for local testing.

Prerequisites:
- `rasa` and `rasa-sdk` installed
- `ngrok` downloaded and available on `PATH` (https://ngrok.com)
- A Telegram account

Steps:

1. Create a bot with BotFather
   - In Telegram, open @BotFather and send `/newbot`.
   - Choose a name and a short username (ends with "bot").
   - BotFather will return an `HTTP API token` (keep it secret).

2. Add Telegram credentials
   - Open `credentials.yml` in the project root and add:

```yaml
telegram:
  access_token: "<YOUR_TELEGRAM_BOT_TOKEN>"
  verify: "<YOUR_BOT_NAME>"
  webhook_url: "<YOUR_PUBLIC_WEBHOOK_URL>"
```

- Replace `<YOUR_TELEGRAM_BOT_TOKEN>` with the token from BotFather.
- For local testing you'll set `webhook_url` after launching ngrok.

3. Start Rasa action server (if you have custom actions)

```cmd
cd c:\Users\akash\Desktop\Chatbot\rasa_eco_chatbot
.\.venv\Scripts\activate
rasa run actions
```

4. Start Rasa server with API enabled

```cmd
cd c:\Users\akash\Desktop\Chatbot\rasa_eco_chatbot
.\.venv\Scripts\activate
rasa run --enable-api --cors "*" --port 5005
```

5. Run ngrok to expose port 5005

```cmd
ngrok http 5005
```

- Copy the HTTPS forwarding URL (e.g. `https://abcd-1234.ngrok.io`).

6. Configure webhook_url in `credentials.yml`
- Set `webhook_url` to `https://abcd-1234.ngrok.io/webhooks/telegram/webhook`.

7. (Re)start Rasa server and action server if necessary.

8. Test the bot in Telegram
- Open your bot in Telegram and send a message. Rasa should receive it and respond.

Troubleshooting
- Check the Rasa server logs for incoming webhook events.
- If messages don't arrive, ensure ngrok is still running and you used the HTTPS URL.
- For production, host Rasa on a stable public server and secure webhook endpoints.

Security note
- Never commit your Telegram token to VCS. Use environment variables or a secrets manager for production.
