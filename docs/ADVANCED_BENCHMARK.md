# Advanced synthetic benchmark

Directed energy costs for current-affected abstract underwater grids, obstacle-aware reverse shortest paths and reserve-constrained frontier routing. Compare unguarded exploration, worst-edge bound, and exact known-map return costs. Energy model is synthetic, not calibrated AUV hydrodynamics.

```bash
python -m abyss.currents --seeds 30 --steps 100
python -m unittest discover -s tests -v
```

All rows and seed-level outputs are retained in results/advanced.json and the CI artifact. Summaries are descriptive, not evidence of statistical significance or external validity. The experiment is synthetic; a negative comparison is an informative outcome. No physical deployment, real sensor validation or scientific novelty is asserted.
