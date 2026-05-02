"""
Telegram Handlers
Command logic, trade proposal approval, mode management.
Modes: manual | auto | hybrid
"""
from __future__ import annotations
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

from core.risk_manager import RiskManager

logger = logging.getLogger(__name__)

EXECUTION_MODE_KEY = "execution:mode"
CONFIDENCE_KEY = "execution:confidence_threshold"


class TelegramHandlers:
    def __init__(self, redis_client, db_conn, risk_manager: RiskManager):
        self.redis = redis_client
        self.db = db_conn
        self.risk = risk_manager

    async def start(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        await update.message.reply_text(
            "🤖 Crypto Execution System online.\n"
            "Commands: /status /pnl /positions /auto_on /auto_off\n"
            "/set_mode <manual|auto|hybrid>\n"
            "/set_confidence <0.0-1.0>\n"
            "/set_risk <param> <value>"
        )

    async def status(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        kill = self.risk.is_kill_switch_active()
        mode = self.redis.get(EXECUTION_MODE_KEY) or b"manual"
        await update.message.reply_text(
            f"🔴 Kill switch: {'ACTIVE' if kill else 'OFF'}\n"
            f"⚙️ Mode: {mode.decode()}"
        )

    async def pnl(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        # TODO: query PostgreSQL for PnL summary
        await update.message.reply_text("📊 PnL data: [query DB]")

    async def positions(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        # TODO: query active positions from connectors
        await update.message.reply_text("📋 Open positions: [query venues]")

    async def auto_on(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        self.redis.set(EXECUTION_MODE_KEY, "auto")
        await update.message.reply_text("✅ Auto execution enabled")

    async def auto_off(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        self.redis.set(EXECUTION_MODE_KEY, "manual")
        await update.message.reply_text("⛔ Auto execution disabled — manual mode")

    async def set_confidence(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        try:
            val = float(ctx.args[0])
            assert 0.0 <= val <= 1.0
            self.redis.set(CONFIDENCE_KEY, str(val))
            await update.message.reply_text(f"✅ Confidence threshold set to {val}")
        except Exception:
            await update.message.reply_text("Usage: /set_confidence <0.0-1.0>")

    async def set_risk(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        # TODO: parse param/value, update DB risk_parameters table, reload RiskManager
        await update.message.reply_text("⚙️ Risk parameter update: [DB update needed]")

    async def set_mode(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        valid = {"manual", "auto", "hybrid"}
        mode = ctx.args[0].lower() if ctx.args else ""
        if mode not in valid:
            await update.message.reply_text("Usage: /set_mode <manual|auto|hybrid>")
            return
        self.redis.set(EXECUTION_MODE_KEY, mode)
        await update.message.reply_text(f"✅ Mode set to {mode}")

    async def send_trade_proposal(self, bot, chat_id: int, proposal) -> None:
        """Send a trade proposal with approve/reject buttons."""
        text = (
            f"📡 *Trade Proposal*\n"
            f"Pair: `{proposal.pair}`\n"
            f"Side: `{proposal.side}`\n"
            f"Entry: `{proposal.entry_price}`\n"
            f"TP: `{proposal.take_profit}`\n"
            f"SL: `{proposal.stop_loss}`\n"
            f"Confidence: `{proposal.confidence:.2%}`\n"
            f"Venue: `{proposal.venue}`\n"
            f"Reason: {proposal.reason}"
        )
        keyboard = InlineKeyboardMarkup([
            [
                InlineKeyboardButton("✅ APPROVE", callback_data=f"approve:{proposal.id}"),
                InlineKeyboardButton("❌ REJECT", callback_data=f"reject:{proposal.id}"),
            ]
        ])
        await bot.send_message(chat_id, text, parse_mode="Markdown", reply_markup=keyboard)

    async def handle_trade_approval(self, update: Update, ctx: ContextTypes.DEFAULT_TYPE) -> None:
        query = update.callback_query
        await query.answer()
        action, proposal_id = query.data.split(":")
        # TODO: route to executor or mark rejected in DB
        await query.edit_message_text(f"{'✅ Approved' if action == 'approve' else '❌ Rejected'}: {proposal_id}")
