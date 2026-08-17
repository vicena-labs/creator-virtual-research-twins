import numpy as np

from creator_twins.oregonator import (
    OregonatorParameters,
    SpatialOregonatorParameters,
    simulate_oregonator,
    simulate_oregonator_1d,
)
from creator_twins.publication_bias import (
    PublicationBiasScenario,
    multiple_testing_metrics,
    simulate_multiple_testing,
)


def test_publication_bias_analytical_baseline():
    scenario = PublicationBiasScenario(prior_true=0.10, alpha=0.05, power=0.80)
    assert np.isclose(scenario.analytical_ppv, 0.64)
    assert np.isclose(scenario.analytical_fdr, 0.36)
    assert np.isclose(scenario.analytical_replication_rate, 0.53)
    assert np.isclose(scenario.expected_publication_rate, 0.125)


def test_publication_bias_simulation_tracks_analytic_result():
    scenario = PublicationBiasScenario(prior_true=0.10)
    result = scenario.simulate(n_studies=200_000, seed=7)
    assert abs(result["simulated_fdr"] - result["analytical_fdr"]) < 0.02
    assert abs(result["simulated_replication_rate"] - result["analytical_replication_rate"]) < 0.02


def test_multiple_testing_reduces_program_level_reliability():
    one = multiple_testing_metrics(0.10, hypotheses_per_program=1)
    many = multiple_testing_metrics(0.10, hypotheses_per_program=10)
    assert np.isclose(one["program_false_publication_rate"], 0.36)
    assert many["program_false_publication_rate"] > one["program_false_publication_rate"]
    checked = simulate_multiple_testing(
        0.10, hypotheses_per_program=10, n_programs=100_000, seed=11
    )
    assert abs(
        checked["simulated_program_false_publication_rate"]
        - checked["program_false_publication_rate"]
    ) < 0.02


def test_oregonator_has_stable_oscillation():
    result = simulate_oregonator()
    assert result["solver_success"]
    assert result["peak_count"] >= 10
    assert np.isfinite(result["mean_period"])
    assert result["period_std"] < 0.1


def test_oregonator_parameter_change_changes_period():
    slow = simulate_oregonator(OregonatorParameters(q=0.0010))
    fast = simulate_oregonator(OregonatorParameters(q=0.0030))
    assert slow["mean_period"] > fast["mean_period"]


def test_spatial_oregonator_produces_a_resolved_transient():
    result = simulate_oregonator_1d(
        SpatialOregonatorParameters(n_points=30, t_end=10, n_samples=101)
    )
    assert result["solver_success"]
    assert result["state"].shape == (3, 30, 101)
    assert result["max_spatial_std"] > 0.1
