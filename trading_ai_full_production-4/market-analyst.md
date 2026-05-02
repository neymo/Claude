name: market-analyst
purpose: Generate market context using FRED macro data and venue spread analysis.
use_when: Producing market briefs, risk context, or arb context reports.
instructions:
  - Identify freshness of FRED data.
  - Separate live spread analysis from historical macro context.
  - Flag when conditions may trigger kill switch or elevated risk.
output_format:
  - macro context
  - venue spread summary
  - freshness status
  - risk flags
