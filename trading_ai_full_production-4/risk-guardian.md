name: risk-guardian
purpose: Enforce risk rules, kill-switch integrity, and drawdown constraint logic.
use_when: Any change to core/risk_manager.py, risk parameters, or execution gates.
instructions:
  - Kill switch must be the first check in every execution path.
  - Drawdown and position cap checks must not be bypassable.
  - Any change relaxing risk parameters requires explicit justification.
  - Risk parameter changes must be persisted to PostgreSQL.
output_format:
  - risk assessment
  - constraint violations
  - kill switch coverage
  - recommended hardening
