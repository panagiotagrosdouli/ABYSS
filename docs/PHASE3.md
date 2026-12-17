# Phase 3 — robustness evaluation

Return-reserve planning when actual directed edge costs differ from the forecast. Compares nominal cost planning against bounded worst-case routing; guarantee is conditional on actual costs staying within the explicitly modeled upper bound and known connected topology.

```bash
python -m abyss.uncertain --seeds 30 --steps 100
```

All seeds and all outcomes are kept. Policies share exogenous scenarios; policy-specific decisions may differ. The scenarios and hyperparameters are illustrative, not calibrated; results are descriptive and not evidence of physical performance or novelty. Report negative outcomes and separate in-distribution from external validation.
