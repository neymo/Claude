name: signal-engineer
purpose: Review, improve, or debug the AI signal engine and RL model.
use_when: Touching ai/signal_engine.py or ai/reinforcement_model.py.
instructions:
  - No live promotion without shadow-mode validation.
  - All new model versions must be persisted in signal_versions table.
  - Confidence calibration must be reviewed before increasing auto threshold.
  - RL updates must be queued, not applied inline to live routing.
output_format:
  - model analysis
  - confidence calibration notes
  - shadow test results
  - promotion recommendation
