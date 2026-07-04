"""
Daily AI-tool practice coach — a Telegram bot.

Sends one message a day with that day's tool, 45-minute hands-on project,
15-minute reading, a tutorial-video search link, and the "AI PM insight."
Tracks progress in a small JSON state file. If a tool takes more than a day,
reply "more time" (or tap the button) and tomorrow continues the same tool
instead of moving on.

Setup:
  1. Create a bot with @BotFather on Telegram, get the token.
  2. Set environment variables (see README.md): TELEGRAM_BOT_TOKEN, TIMEZONE,
     SEND_HOUR, SEND_MINUTE, STATE_FILE.
  3. pip install -r requirements.txt
  4. python main.py
  5. In Telegram, open a chat with your bot and send /start.
"""

import json
import logging
import os
from datetime import time
from zoneinfo import ZoneInfo

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from plan_data import PLAN

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("daily-ai-coach")

TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
STATE_FILE = os.environ.get("STATE_FILE", "state.json")
TIMEZONE = os.environ.get("TIMEZONE", "UTC")
SEND_HOUR = int(os.environ.get("SEND_HOUR", "8"))
SEND_MINUTE = int(os.environ.get("SEND_MINUTE", "0"))

DEFAULT_STATE = {
    "chat_id": None,
    "day_index": 1,        # which day of PLAN we're on (1-20)
    "extension_count": 0,  # how many extra days spent on the current tool
    "waiting_feedback": False,
    "completed": False,
}

FEEDBACK_KB = InlineKeyboardMarkup(
    [
        [
            InlineKeyboardButton("Done for today", callback_data="done"),
            InlineKeyboardButton("Need more time", callback_data="extend"),
        ]
    ]
)


def load_state() -> dict:
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE) as f:
            return {**DEFAULT_STATE, **json.load(f)}
    return dict(DEFAULT_STATE)


def save_state(state: dict) -> None:
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)


state = load_state()


def plan_for(day_index: int):
    if 1 <= day_index <= len(PLAN):
        return PLAN[day_index - 1]
    return None


def format_day_message(entry: dict, extension_count: int) -> str:
    header = f"Day {entry['day']}/{len(PLAN)} — {entry['tool']}"
    if extension_count:
        header += f" (continued, attempt {extension_count + 1})"

    lines = [header, entry["week"], ""]
    lines.append("WHAT TO DO TODAY (~45 min):")
    for i, step in enumerate(entry["steps"], 1):
        lines.append(f"{i}. {step}")
    lines.append("")

    lines.append("15-MIN READING:")
    lines.append(entry["reading_title"])
    if entry.get("reading_link"):
        lines.append(entry["reading_link"])
    lines.append("")

    yt_query = entry["tool"].replace(" ", "+")
    lines.append("TUTORIAL VIDEO:")
    lines.append(f"https://www.youtube.com/results?search_query={yt_query}+tutorial")
    lines.append("")

    lines.append(f"AI PM INSIGHT: {entry['insight']}")
    return "\n".join(lines)


def advance_day(reset_extension: bool = True) -> None:
    state["day_index"] += 1
    if reset_extension:
        state["extension_count"] = 0
    state["waiting_feedback"] = False
    save_state(state)


def extend_day() -> None:
    state["extension_count"] += 1
    state["waiting_feedback"] = False
    save_state(state)


async def send_today(context: ContextTypes.DEFAULT_TYPE, force: bool = False) -> None:
    if not state.get("chat_id") or state.get("completed"):
        return

    entry = plan_for(state["day_index"])
    if not entry:
        state["completed"] = True
        save_state(state)
        await context.bot.send_message(
            state["chat_id"],
            "You've completed all 20 days! Send /restart to loop back with more "
            "depth — pick one tool per category from the plan and go deeper.",
        )
        return

    if state["waiting_feedback"] and not force:
        # Yesterday's day was never resolved — check in instead of silently moving on.
        await context.bot.send_message(
            state["chat_id"],
            f"Quick check-in on Day {entry['day']} ({entry['tool']}) — "
            "did you finish, or do you need another day on it?",
            reply_markup=FEEDBACK_KB,
        )
        return

    text = format_day_message(entry, state["extension_count"])
    await context.bot.send_message(state["chat_id"], text, reply_markup=FEEDBACK_KB)
    state["waiting_feedback"] = True
    save_state(state)


async def daily_job(context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_today(context)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state["chat_id"] = update.effective_chat.id
    save_state(state)
    await update.message.reply_text(
        f"You're set. I'll message you daily around {SEND_HOUR:02d}:{SEND_MINUTE:02d} "
        f"({TIMEZONE}) with that day's AI tool practice.\n\n"
        "Tap the buttons under each message, or reply 'done' / 'more time'.\n"
        "/status — see where you are\n"
        "/send — get today's message right now\n"
        "/restart — go back to Day 1"
    )
    await send_today(context, force=True)


async def status_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    entry = plan_for(state["day_index"])
    if state.get("completed") or not entry:
        await update.message.reply_text(
            "You've finished all 20 days. Send /restart to loop back with more depth."
        )
        return
    msg = f"Day {entry['day']}/{len(PLAN)} — {entry['tool']}"
    if state["extension_count"]:
        msg += f" (extended {state['extension_count']}x)"
    msg += f"\nWaiting on your feedback: {'yes' if state['waiting_feedback'] else 'no'}"
    await update.message.reply_text(msg)


async def send_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await send_today(context, force=True)


async def restart_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    state["day_index"] = 1
    state["extension_count"] = 0
    state["waiting_feedback"] = False
    state["completed"] = False
    save_state(state)
    await update.message.reply_text("Reset to Day 1.")
    await send_today(context, force=True)


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    await query.answer()

    if query.data == "done":
        advance_day(reset_extension=True)
        nxt = plan_for(state["day_index"])
        suffix = f"\n\nMarked done. Tomorrow: {nxt['tool']}" if nxt else (
            "\n\nThat was the last day — you've completed the whole plan!"
        )
        if not nxt:
            state["completed"] = True
            save_state(state)
        await query.edit_message_text(query.message.text + suffix)

    elif query.data == "extend":
        extend_day()
        await query.edit_message_text(
            query.message.text
            + f"\n\nNo problem — tomorrow continues the same tool (attempt "
            f"{state['extension_count'] + 1}). Reply here anytime with what's "
            "slowing you down and I'll factor it in."
        )


async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    txt = (update.message.text or "").strip().lower()

    if txt in ("done", "finished", "complete", "yes"):
        advance_day(reset_extension=True)
        nxt = plan_for(state["day_index"])
        if nxt:
            await update.message.reply_text(f"Marked done. Tomorrow: {nxt['tool']}")
        else:
            state["completed"] = True
            save_state(state)
            await update.message.reply_text(
                "That was the last day — you've completed the whole plan! "
                "Send /restart to loop back with more depth."
            )

    elif txt in ("more time", "extend", "stuck", "not done", "no"):
        extend_day()
        await update.message.reply_text(
            f"No problem — tomorrow continues the same tool (attempt "
            f"{state['extension_count'] + 1})."
        )

    else:
        await update.message.reply_text(
            "Tap a button above, or reply 'done' / 'more time'. /status to check progress."
        )


def main() -> None:
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("status", status_cmd))
    app.add_handler(CommandHandler("send", send_cmd))
    app.add_handler(CommandHandler("restart", restart_cmd))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))

    tz = ZoneInfo(TIMEZONE)
    app.job_queue.run_daily(daily_job, time(hour=SEND_HOUR, minute=SEND_MINUTE, tzinfo=tz))

    log.info("Bot starting. Daily send time: %02d:%02d %s", SEND_HOUR, SEND_MINUTE, TIMEZONE)
    app.run_polling()


if __name__ == "__main__":
    main()
