INSERT INTO risk_parameters (param_name, param_value) VALUES
  ('max_position_size_usd', 10000),
  ('max_drawdown_pct', 0.10),
  ('slippage_threshold_pct', 0.005),
  ('confidence_threshold', 0.75)
ON CONFLICT (param_name) DO NOTHING;
