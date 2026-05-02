"""
Telegram Bot
Human-in-the-loop control, trade proposal approval, performance monitoring.
"""
from __future__ import annotations
import logging
import os
from telegram.ext import Application, CommandHandler, CallbackQueryHandler

from telegram.handlers import TelegramHandlers

logger = logging.getLogger(__name__)

ALLOWED_CHAT_IDS = set(
    int(x) for x in os.getenv("TELEGRAM_ALLOWED_CHAT_IDS", "").split(",") if x.strip()
)


def build_app(handlers: TelegramHandlers) -> Application:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("TELEGRAM_BOT_TOKEN not set")

    app = Application.builder().token(token).build()

    app.add_handler(CommandHandler("start", handlers.start))
    app.add_handler(CommandHandler("status", handlers.status))
    app.add_handler(CommandHandler("pnl", handlers.pnl))
    app.add_handler(CommandHandler("positions", handlers.positions))
    app.add_handler(CommandHandler("auto_on", handlers.auto_on))
    app.add_handler(CommandHandler("auto_off", handlers.auto_off))
    app.add_handler(CommandHandler("set_confidence", handlers.set_confidence))
    app.add_handler(CommandHandler("set_risk", handlers.set_risk))
    app.add_handler(CommandHandler("set_mode", handlers.set_mode))
    app.add_handler(CallbackQueryHandler(handlers.handle_trade_approval))

    return app
