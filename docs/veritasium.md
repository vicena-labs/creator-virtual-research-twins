# Veritasium: a reproducibility companion

**Source:** [Is Most Published Research Wrong?](https://www.youtube.com/watch?v=42QuXLucH3Q)

## Value to the creator

This is not a generic AI advertisement. It is a compact reproducibility companion that lets viewers change the prior probability of a true hypothesis, alpha, and power, then inspect the effect on published false-discovery and replication rates.

The package adds:

- an analytical derivation beside Monte Carlo output;
- deterministic seeds and unit tests;
- a sensitivity curve instead of one headline number;
- an explicit warning that the assumed model is not a measurement of all science;
- a clean path to extend the model with multiple testing, heterogeneity, or preregistration.

## Result under the included baseline

With alpha = 0.05 and power = 0.80:

- prior true rate 10%: analytical FDR 36.0%, replication probability 53.0%;
- prior true rate 1%: analytical FDR 86.1%, replication probability 15.4%.

These are model outputs under stated assumptions, not claims about the video’s data.

## Suggested collaboration

Invite the creator or producer to choose a parameterization or critique the assumptions. A useful follow-up could compare a simple base-rate model with one including multiple testing and study heterogeneity.
