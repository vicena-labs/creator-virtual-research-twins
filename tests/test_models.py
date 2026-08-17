import numpy as np

from creator_twins.oregonator import OregonatorParameters, simulate_oregonator
from creator_twins.publication_bias import PublicationBiasScenario


def test_publication_bias_analytical_baseline():
    scenario = PublicationBiasScenario(prior_true=0.10, alpha=0.05, power=0.80)
    assert np.isclose(scenario.analytical_ppv, 0.64)
    assert np.isclose(scenario.analytical_fdr, 0.36)
    assert np.isclose(scenario.analytical_replication_rate, 0.53)


def test_publication_bias_simulation_tracks_analytic_result():
    scenario = PublicationBiasScenario(prior_true=0.10)
    result = scenario.simulate(n_studies=200_000, seed=7)
    assert abs(result["simulated_fdr"] - result["analytical_fdr"]) < 0.02
    assert abs(result["simulated_replication_rate"] - result["analytical_replication_rate"]) < 0.02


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
