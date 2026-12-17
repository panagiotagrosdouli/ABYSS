# Robust energy-reserve planning under directed cost uncertainty

**Working manuscript — not submitted; novelty and external validation pending.**

## Abstract
We investigate robust energy-reserve planning under directed cost uncertainty using controlled reproducible synthetic experiments and a ROS 2 Jazzy research adapter. At modeled uncertainty 2, nominal return rate was 40%, reserve satisfaction 6.67%, and mean exploration 24.43 cells. Robust return and reserve satisfaction were 100%, with mean exploration 21.67 cells. The guarantee depends on known topology and a valid worst-case cost bound. The findings are conditional on the constructed scenario generator and are not hardware evidence.

## Method
Known connected directed grid, uncertain edge costs with a specified bound, reverse Dijkstra return planning, and a conservative energy reserve constraint. The adapter returns mission metrics, not AUV actuation. Compare policies on shared exogenous scenarios; retain all seeds and failure outcomes.

## Results
At modeled uncertainty 2, nominal return rate was 40%, reserve satisfaction 6.67%, and mean exploration 24.43 cells. Robust return and reserve satisfaction were 100%, with mean exploration 21.67 cells. The guarantee depends on known topology and a valid worst-case cost bound. See [benchmark run](https://github.com/panagiotagrosdouli/ABYSS/actions/runs/50030994118) and [figure](../docs/figures/phase3.svg). 11 unit tests passed in the ROS 2 container and a valid request plus an invalid request were evaluated over DDS in [the integration run](https://github.com/panagiotagrosdouli/ABYSS/actions/runs/50032070930).

## Limitations
Descriptive means do not establish significance or novelty. No calibrated physical dynamics, real robot deployment, or independent dataset performance is claimed. The adapter is research-only JSON transport, not a safety-rated controller.

## External evaluation
Use authorized underwater visual-inertial-pressure sequences for trajectory and localization conditions, not as ground-truth energy measurements. Energy validation separately requires measured propulsion power/current and voltage or a calibrated vehicle model with current estimates. Derive directed costs and bounds from training missions, then test on held-out missions including out-of-bound events and report return failures.

## Data availability
Synthetic scripts and CI artifacts are available in this repository. Proposed external source: [AQUALOC](https://www.lirmm.fr/aqualoc/); no external data copied or evaluated in this draft.
