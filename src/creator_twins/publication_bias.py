"""Transparent base-rate/publication-selection model.

This is a teaching and sensitivity-analysis model, not an estimate of real
research prevalence. It models one-sided z-tests with significance-only
publication and a matched replication.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from scipy.stats import norm


@dataclass(frozen=True)
class PublicationBiasScenario:
    """A minimal publication-selection scenario."""

    prior_true: float
    alpha: float = 0.05
    power: float = 0.80

    def __post_init__(self) -> None:
        if not 0 < self.prior_true < 1:
            raise ValueError("prior_true must be between 0 and 1")
        if not 0 < self.alpha < 1:
            raise ValueError("alpha must be between 0 and 1")
        if not 0 < self.power < 1:
            raise ValueError("power must be between 0 and 1")

    @property
    def analytical_ppv(self) -> float:
        null_prior = 1.0 - self.prior_true
        numerator = self.prior_true * self.power
        return numerator / (numerator + null_prior * self.alpha)

    @property
    def analytical_fdr(self) -> float:
        return 1.0 - self.analytical_ppv

    @property
    def analytical_replication_rate(self) -> float:
        return self.analytical_ppv * self.power + (1.0 - self.analytical_ppv) * self.alpha

    def simulate(self, n_studies: int = 100_000, seed: int = 20260817) -> dict[str, Any]:
        """Simulate significance-only publication and one matched replication."""
        if n_studies < 1:
            raise ValueError("n_studies must be positive")
        rng = np.random.default_rng(seed)
        critical_z = norm.ppf(1.0 - self.alpha)
        alternative_mean = critical_z + norm.ppf(self.power)
        truth = rng.random(n_studies) < self.prior_true
        z = rng.normal(np.where(truth, alternative_mean, 0.0), 1.0)
        p_values = 1.0 - norm.cdf(z)
        published = p_values < self.alpha
        selected_truth = truth[published]
        if selected_truth.size == 0:
            raise RuntimeError("simulation produced no significant findings")
        replication = rng.random(selected_truth.size) < np.where(
            selected_truth, self.power, self.alpha
        )
        false_discoveries = int((~selected_truth).sum())
        total_published = int(selected_truth.size)
        return {
            "n_studies": int(n_studies),
            "n_published": total_published,
            "simulated_fdr": false_discoveries / total_published,
            "simulated_ppv": 1.0 - false_discoveries / total_published,
            "simulated_replication_rate": float(replication.mean()),
            "analytical_fdr": self.analytical_fdr,
            "analytical_ppv": self.analytical_ppv,
            "analytical_replication_rate": self.analytical_replication_rate,
        }
