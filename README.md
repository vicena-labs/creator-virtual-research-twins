# Creator Virtual Research Twins

Reproducible, source-linked computational companions for science creators.

**Release 0.2.0** is designed to make a creator's review time worthwhile. It
contains two original, inspectable demonstrations:

1. **Veritasium — publication bias and replication**
   A Monte Carlo and analytical model showing how prior plausibility, power,
   alpha, significance-only publication, and extra search degrees of freedom
   affect what gets published.
2. **NileRed — Belousov–Zhabotinsky oscillator**
   A safe, abstract Oregonator model that measures oscillation period and adds a
   one-dimensional reaction-diffusion transient suitable for later comparison
   with anonymized video data.

The project adds scientific value to the original videos: it exposes
assumptions, equations, sensitivity analyses, validation checks, and a clear
path for creator critique. It does not copy creator footage, narration,
thumbnails, or graphics.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
pytest -q
creator-twin all --output-dir outputs
```

The last command regenerates the figures, CSV sweeps, spatial field, and
`outputs/release_manifest.json`. The notebooks in [`notebooks/`](notebooks/)
provide a cell-by-cell route for readers who want to inspect or modify the
analysis.

## Creator review packet

Start with [`docs/CREATOR_REVIEW.md`](docs/CREATOR_REVIEW.md). It is a focused
10-minute review path with the two decisions that matter most:

- Veritasium: choose or reject the model's assumptions about search breadth and
  prior plausibility;
- NileRed: decide whether an abstract spatial transient is worth calibrating
  against an anonymized intensity trace.

## Creator-specific briefs

- [Veritasium collaboration brief](docs/veritasium.md)
- [NileRed collaboration brief](docs/nilered.md)
- [How this adds value](docs/CREATOR_VALUE.md)
- [Remote-compute routing note](docs/REMOTE_COMPUTE.md)
- [Sources and attribution](docs/SOURCES.md)

## Scientific status

These are transparent educational/research prototypes, not calibrated claims
about the creators' experiments or about the prevalence of false research
findings. The spatial Oregonator is dimensionless; the program-level
multiple-testing result is a defined toy model. Assumptions and limitations are
part of the deliverable.

## License

Repository-owned code and documentation are released under the [Zero-Clause BSD
license](LICENSE). External videos, papers, trademarks, names, and third-party
material remain owned by their respective rights holders.
