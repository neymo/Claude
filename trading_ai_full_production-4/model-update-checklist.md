# Model Update Checklist

- [ ] New model trained on current data
- [ ] Shadow mode deployed (no live execution)
- [ ] 100+ shadow observations collected
- [ ] Win rate vs baseline calculated
- [ ] Slippage improvement confirmed
- [ ] Statistical significance confirmed (p < 0.05)
- [ ] New version logged in signal_versions table
- [ ] `scripts/promote-model.sh <version>` run
- [ ] Previous version retained in DB for rollback
