# Daily AI Coach — Telegram Bot

Sends you one message a day from the 20-day AI-tool practice plan: what to do
(~45 min), what to read (~15 min), a tutorial-video search link, and the "AI
PM insight" for the day. If a tool takes longer than expected, reply **"more
time"** (or tap the button) and tomorrow continues the *same* tool instead of
moving on — the bot always checks in with you rather than assuming.

Commands once it's running: `/start`, `/status`, `/send` (get today's message
now), `/restart` (back to Day 1).

---

## 1. Create the Telegram bot (2 minutes, free)

1. In Telegram, open a chat with **@BotFather**.
2. Send `/newbot`, give it a name and a username (must end in `bot`, e.g. `gauri_ai_coach_bot`).
3. BotFather replies with a **token** that looks like `123456789:AAExampleToken`. Copy it — this is your `TELEGRAM_BOT_TOKEN`.
4. Open a chat with your new bot and send `/start` once you've deployed it (step 3 below) so it knows your chat ID.

## 2. Deploy to Railway (free tier, runs 24/7)

1. Go to [railway.app](https://railway.app) and sign up (GitHub login is fastest).
2. Create a **New Project** → **Empty Project**.
3. Add a service: **Deploy from a repo** if you push this folder to a GitHub repo, or use the **Railway CLI** to deploy this folder directly:
   ```bash
   npm i -g @railway/cli
   cd daily-ai-coach-bot
   railway login
   railway init
   railway up
   ```
4. In the Railway service's **Settings → Variables**, add:
   | Variable | Value |
   |---|---|
   | `TELEGRAM_BOT_TOKEN` | the token from BotFather |
   | `TIMEZONE` | your IANA timezone, e.g. `Asia/Kolkata` |
   | `SEND_HOUR` | hour of day to send, 24h format, e.g. `8` |
   | `SEND_MINUTE` | e.g. `0` |
   | `STATE_FILE` | `/data/state.json` (see step 5 — needs a volume) |
5. In **Settings → Volumes**, attach a volume mounted at `/data`. This is important: without it, your day/progress tracking resets every time Railway restarts the service.
6. In **Settings → Deploy**, set the **Start Command** to `python main.py` (Railway usually picks this up from the `Procfile`, but set it explicitly if it doesn't deploy as a worker).
7. Deploy. Check the **Logs** tab for `Bot starting. Daily send time: ...` — that confirms it's live.
8. In Telegram, message your bot `/start`. It will reply and immediately send Day 1.

From then on, it messages you automatically at the time you set, every day, whether or not your computer is on.

## 3. Running it locally instead (optional / for testing)

```bash
cd daily-ai-coach-bot
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
export TELEGRAM_BOT_TOKEN="your-token"
export TIMEZONE="Asia/Kolkata"
export SEND_HOUR=8
export SEND_MINUTE=0
python main.py
```
This only sends messages while this process is running. To have it survive your computer restarting, set it up as a login item / service (e.g. `launchd` on macOS, Task Scheduler on Windows) — ask me and I'll write that config for your OS.

## How the extension logic works

- Every day's message ends with two buttons: **Done for today** / **Need more time**.
- Tap **Done** → tomorrow moves to the next tool.
- Tap **Need more time** → tomorrow re-sends the *same* day's message, marked "attempt 2" (then 3, etc.), so you keep working the same tool instead of falling behind.
- If you never respond to a day's message at all, the next scheduled send won't silently skip ahead — it asks "did you finish, or need another day?" first.
- Progress lives in `state.json` (or wherever `STATE_FILE` points) — day number, extension count, and whether you're mid-feedback.

## Editing the plan

All 20 days live in `plan_data.py` as a plain Python list — edit steps, readings,
or swap in a different tool for any day, then redeploy (`railway up`, or just
push to your connected repo).

## Notes on what's included vs. not

- **Video links** are YouTube *search* links (`youtube.com/results?search_query=...`), not a single hand-picked video — tutorial quality and availability shift too often to hardcode a specific URL reliably. Pick whichever top result looks best that day.
- **Newsletter reading** only appears on days 5, 10, 15, 20 ("Insight Fridays"), matching what you asked for — daily reading is tool-specific docs/articles, not a newsletter.
