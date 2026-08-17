# Repository Instructions

- Preserve source attribution and do not copy creator footage, narration, thumbnails, or proprietary graphics.
- Keep all model assumptions, units, parameter provenance, and limitations explicit.
- Treat the Veritasium result as a toy statistical model, not an estimate of real-world false research prevalence.
- Treat the NileRed model as normalized Oregonator kinetics only; never add reagent recipes, quantities, preparation, heating, mixing, or waste-handling instructions.
- Run `pytest -q` before release.
- Use notebooks for user-visible exploratory work; keep reusable model logic in `src/creator_twins/`.
- Do not submit paid or remote jobs from notebooks. Remote-compute routing is documented in `docs/REMOTE_COMPUTE.md`.
