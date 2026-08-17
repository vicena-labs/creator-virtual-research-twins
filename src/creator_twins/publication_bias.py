"""Transparent publication-selection and research-program models.

The functions in this module are deliberately explicit about their unit of
analysis. The base model describes one hypothesis at a time. The optional
multiple-testing model describes a research program containing several
independent hypotheses and a publication rule of "publish if any result is
nominally significant". Neither model is an estimate of real-world science;
they are parameterized thought experiments that make assumptions testable.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Iterable

import numpy as np
from scipy.stats import norm


def _validate_probability(name: str, value: float) -> None:
    if not 0 < value < 1:
        raise ValueError(f"{name} must be between 0 and 1")


@dataclass(frozen=True)
class PublicationBiasScenario:
    """A minimal one-hypothesis publication-selection scenario."""

    prior_true: float
    alpha: float = 0.05
    power: float = 0.80

    def __post_init__(self) -> None:
        _validate_probability("prior_true", self.prior_true)
        _validate_probability("alpha", self.alpha)
        _validate_probability("power", self.power)

    @property
    def expected_publication_rate(self) -> float:
        """Probability that a randomly selected study is published."""
        return self.prior_true * self.power + (1.0 - self.prior_true) * self.alpha

    @property
    def analytical_ppv(self) -> float:
        """P(true | published), also called the positive predictive value."""
        numerator = self.prior_true * self.power
        return numerator / self.expected_publication_rate

    @property
    def analytical_fdr(self) -> float:
        """P(false | published) under the stated model."""
        return 1.0 - self.analytical_ppv

    @property
    def analytical_replication_rate(self) -> float:
        """Probability that a published result is significant again."""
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
            "publication_rate": total_published / n_studies,
            "simulated_fdr": false_discoveries / total_published,
            "simulated_ppv": 1.0 - false_discoveries / total_published,
            "simulated_replication_rate": float(replication.mean()),
            "analytical_fdr": self.analytical_fdr,
            "analytical_ppv": self.analytical_ppv,
            "analytical_replication_rate": self.analytical_replication_rate,
        }


def multiple_testing_metrics(
    prior_true: float,
    alpha: float = 0.05,
    power: float = 0.80,
    hypotheses_per_program: int = 1,
) -> dict[str, float | int]:
    """Return program-level metrics for a nominal-significance publication rule.

    The program contains one focal hypothesis whose prior truth probability is
    ``prior_true`` plus ``hypotheses_per_program - 1`` null search degrees of
    freedom. The focal true hypothesis is significant with probability
    ``power``; each null is significant with probability ``alpha``. The program
    is published when at least one result is significant. This isolates the
    multiple-testing effect: extra search degrees of freedom add null findings
    without adding another chance that the focal claim is true.
    ``program_false_publication_rate`` means the published program contains no
    significant true focal result; it is not the same quantity as a
    false-discovery rate over individual hypotheses.
    """
    _validate_probability("prior_true", prior_true)
    _validate_probability("alpha", alpha)
    _validate_probability("power", power)
    if not isinstance(hypotheses_per_program, (int, np.integer)) or hypotheses_per_program < 1:
        raise ValueError("hypotheses_per_program must be a positive integer")

    m = int(hypotheses_per_program)
    extra_nulls = m - 1
    true_significant = prior_true * power
    focal_null_significant = (1.0 - prior_true) * alpha
    no_focal_significance = 1.0 - true_significant - focal_null_significant
    no_any_significance = no_focal_significance * (1.0 - alpha) ** extra_nulls
    published = 1.0 - no_any_significance
    no_true_significance = 1.0 - true_significant
    false_only_published = max(0.0, no_true_significance - no_any_significance)
    false_rate = false_only_published / published
    return {
        "prior_true": float(prior_true),
        "alpha": float(alpha),
        "power": float(power),
        "hypotheses_per_program": m,
        "program_publication_rate": published,
        "program_false_publication_rate": false_rate,
        "program_true_publication_rate": 1.0 - false_rate,
        "expected_true_significant": true_significant,
        "expected_null_significant": focal_null_significant + extra_nulls * alpha,
        "expected_total_significant": true_significant + focal_null_significant + extra_nulls * alpha,
    }


def simulate_multiple_testing(
    prior_true: float,
    alpha: float = 0.05,
    power: float = 0.80,
    hypotheses_per_program: int = 10,
    n_programs: int = 100_000,
    seed: int = 20260817,
) -> dict[str, float | int]:
    """Monte Carlo check of :func:`multiple_testing_metrics`."""
    if n_programs < 1:
        raise ValueError("n_programs must be positive")
    expected = multiple_testing_metrics(prior_true, alpha, power, hypotheses_per_program)
    rng = np.random.default_rng(seed)
    truth = np.zeros((n_programs, hypotheses_per_program), dtype=bool)
    truth[:, 0] = rng.random(n_programs) < prior_true
    significant = rng.random((n_programs, hypotheses_per_program)) < np.where(
        truth, power, alpha
    )
    published = significant.any(axis=1)
    if not published.any():
        raise RuntimeError("simulation produced no published programs")
    false_only = published & ~np.any(significant & truth, axis=1)
    return {
        **expected,
        "n_programs": int(n_programs),
        "simulated_program_publication_rate": float(published.mean()),
        "simulated_program_false_publication_rate": float(false_only.sum() / published.sum()),
    }


def parameter_sweep(
    prior_values: Iterable[float],
    alpha_values: Iterable[float] = (0.05,),
    power: float = 0.80,
    hypotheses_per_program: int = 1,
) -> list[dict[str, float | int]]:
    """Build a serializable grid for reports and CSV export."""
    rows: list[dict[str, float | int]] = []
    prior_values = list(prior_values)
    alpha_values = list(alpha_values)
    for alpha in alpha_values:
        for prior_true in prior_values:
            if hypotheses_per_program == 1:
                scenario = PublicationBiasScenario(prior_true, alpha, power)
                rows.append(
                    {
                        "prior_true": float(prior_true),
                        "alpha": float(alpha),
                        "power": float(power),
                        "hypotheses_per_program": 1,
                        "publication_rate": scenario.expected_publication_rate,
                        "fdr": scenario.analytical_fdr,
                        "ppv": scenario.analytical_ppv,
                        "replication_rate": scenario.analytical_replication_rate,
                    }
                )
            else:
                metrics = multiple_testing_metrics(
                    prior_true, alpha, power, hypotheses_per_program
                )
                rows.append(
                    {
                        "prior_true": float(prior_true),
                        "alpha": float(alpha),
                        "power": float(power),
                        "hypotheses_per_program": int(hypotheses_per_program),
                        "publication_rate": metrics["program_publication_rate"],
                        "fdr": metrics["program_false_publication_rate"],
                        "ppv": metrics["program_true_publication_rate"],
                        "replication_rate": float("nan"),
                    }
                )
    return rows
