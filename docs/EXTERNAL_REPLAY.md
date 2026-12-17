# Observed-current energy proxy replay

Uses NOAA historical observed current speed and direction, not predictions. For a fixed 100 m outbound and return leg at 1 m/s through-water speed, compare nominal and measured-current travel-time proxy with a reserve; current assumed spatially constant and frozen per mission, no hydrodynamic or battery calibration.

Source: https://api.tidesandcurrents.noaa.gov/api/dev/. Inputs fetched at runtime, hashes retained; no raw dataset redistribution. Run `python -m abyss.external_eval`. The external workflow must pass before any measured result is claimed.
