# Creator Virtual Research Twins

Reproducible, source-linked computational companions for science creators.

This repository contains two original, inspectable demonstrations:

1. **Veritasium — publication bias and replication**
   A Monte Carlo and analytical model showing how prior plausibility, power, alpha, and significance-based publication affect false-discovery and replication rates.
2. **NileRed — Belousov–Zhabotinsky oscillator**
   A safe, abstract Oregonator-kinetics model that reproduces qualitative oscillatory behavior and measures period sensitivity.

The project is designed to add scientific value to the original videos: it exposes assumptions, equations, validation checks, parameter sweeps, and reproducible outputs. It does not copy creator footage, narration, thumbnails, or graphics.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
pytest -q
```

The notebooks are in [`notebooks/`](notebooks/). They were executed in Vicena Science Computer before packaging. Static outputs and CSV sweeps are in [`outputs/`](outputs/).

## Creator-specific briefs

- [Veritasium collaboration brief](docs/veritasium.md)
- [NileRed collaboration brief](docs/nilered.md)
- [How this adds value](docs/CREATOR_VALUE.md)
- [Remote-compute routing note](docs/REMOTE_COMPUTE.md)
- [Sources and attribution](docs/SOURCES.md)

## Scientific status

These are transparent educational/research prototypes, not calibrated claims about the creators' experiments or about the prevalence of false research findings. Assumptions and limitations are part of the deliverable.

## License

Repository-owned code and documentation are released under the [Zero-Clause BSD license](LICENSE). External videos, papers, trademarks, names, and third-party material remain owned by their respective rights holders.
