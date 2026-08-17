# Veritasium: a reproducibility companion

**Source:** [Is Most Published Research Wrong?](https://www.youtube.com/watch?v=42QuXLucH3Q)

## Why this deserves creator time

The first release showed that prior plausibility, power, and significance-only
selection change the reliability of published findings. Release 0.2 adds a
second layer that is easy to challenge on camera: **what happens when one focal
claim is surrounded by additional null search degrees of freedom?**

The creator does not need to rebuild the analysis. The reproducible release
already contains the equations, Monte Carlo checks, CSV sweeps, tests, and a
single-command output generator.

## Included analyses

- analytical PPV/FDR/replication calculation for one hypothesis;
- Monte Carlo validation with deterministic seeds;
- sensitivity curve over prior plausibility;
- program-level selection model with one focal claim plus additional null tests;
- analytical-versus-Monte-Carlo check for the multiple-testing extension;
- explicit definitions separating individual-result FDR from false-only
  published-program rate.

## Included baseline outputs

With alpha = 0.05 and power = 0.80:

- prior true rate 10%, one hypothesis: analytical FDR **36.0%** and replication
  probability **53.0%**;
- prior true rate 10%, one focal claim plus 9 null search degrees of freedom:
  false-only published-program rate **82.2%** and program publication rate
  **44.9%**; Monte Carlo gives **81.9%** and **44.9%** respectively.

These are model outputs under stated assumptions, not claims about the video or
about the prevalence of false findings in science.

## The useful next experiment

Let the creator choose the prior, power, alpha, and number of search degrees of
freedom—or reject the model and specify a better one. A next release can add
researcher heterogeneity, selective reporting, preregistration, or a direct
comparison of correction strategies.
