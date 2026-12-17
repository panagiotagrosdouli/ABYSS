# External evaluation protocol (planned, not executed)

Candidate source: [AQUALOC](https://www.lirmm.fr/aqualoc/). Check current dataset access and license terms; do not redistribute restricted data. Record source version, official citation, file SHA-256, sequence split, preprocessing parameters and excluded records.

Use authorized underwater visual-inertial-pressure sequences for trajectory and localization conditions, not as ground-truth energy measurements. Energy validation separately requires measured propulsion power/current and voltage or a calibrated vehicle model with current estimates. Derive directed costs and bounds from training missions, then test on held-out missions including out-of-bound events and report return failures.

Acceptance: preserve all failed trials, report confidence intervals over independent sequences/objects rather than correlated frames, and distinguish real measurements from injected faults or simulation. No external dataset results currently claimed.
