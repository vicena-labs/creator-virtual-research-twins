"""Normalized Oregonator kinetics for a safe BZ-reaction twin."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks


@dataclass(frozen=True)
class OregonatorParameters:
    """Dimensionless reduced-kinetics parameters."""

    epsilon: float = 0.01
    q: float = 0.002
    f: float = 1.4

    def __post_init__(self) -> None:
        if min(self.epsilon, self.q, self.f) <= 0:
            raise ValueError("epsilon, q, and f must be positive")


def oregonator_rhs(_time: float, state: np.ndarray, params: OregonatorParameters) -> list[float]:
    """Return the dimensionless Oregonator derivatives."""
    x, y, z = state
    dx = (params.q * y - x * y + x * (1.0 - x)) / params.epsilon
    dy = (-params.q * y - x * y + params.f * z) / params.epsilon
    dz = x - z
    return [dx, dy, dz]


def simulate_oregonator(
    params: OregonatorParameters = OregonatorParameters(),
    initial_state: tuple[float, float, float] = (1.0, 1.0, 1.0),
    t_end: float = 200.0,
    transient: float = 50.0,
    n_samples: int = 20_001,
) -> dict[str, Any]:
    """Integrate the reduced model and estimate the x-oscillation period."""
    if t_end <= transient or n_samples < 100:
        raise ValueError("require t_end > transient and n_samples >= 100")
    sol = solve_ivp(
        lambda t, u: oregonator_rhs(t, u, params),
        (0.0, t_end),
        np.asarray(initial_state, dtype=float),
        method="LSODA",
        rtol=1e-8,
        atol=1e-10,
        max_step=0.1,
        dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    time = np.linspace(0.0, t_end, n_samples)
    state = sol.sol(time)
    transient_mask = time > transient
    peaks, _ = find_peaks(state[0, transient_mask], prominence=0.05, distance=50)
    peak_times = time[transient_mask][peaks]
    periods = np.diff(peak_times)
    return {
        "time": time,
        "state": state,
        "peak_times": peak_times,
        "mean_period": float(periods.mean()) if periods.size else float("nan"),
        "period_std": float(periods.std()) if periods.size else float("nan"),
        "peak_count": int(peak_times.size),
        "solver_success": bool(sol.success),
    }
