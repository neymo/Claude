Review the execution routing logic in core/execution_router.py.

Check:
- routing rules match the spec
- venue scoring is correctly weighted
- fallback venues are defined
- kill switch is checked before routing

Return: gaps, mismatches, and fixes.
