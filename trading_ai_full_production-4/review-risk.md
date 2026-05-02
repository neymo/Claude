Review risk_manager.py for kill switch, drawdown, and slippage enforcement.

Verify:
- kill switch is the first gate
- drawdown check triggers kill switch
- slippage check rejects fills above threshold
- risk parameters are loaded from DB

Return: gaps and hardening steps.
