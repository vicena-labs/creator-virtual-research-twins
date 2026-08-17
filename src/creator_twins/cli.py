"""Command-line release generator for the creator twin package."""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np

from .oregonator import (
    OregonatorParameters,
    SpatialOregonatorParameters,
    simulate_oregonator,
    simulate_oregonator_1d,
)
from .publication_bias import (
    PublicationBiasScenario,
    multiple_testing_metrics,
    parameter_sweep,
    simulate_multiple_testing,
)


VERSION = "0.2.0"


def _write_csv(path: Path, rows: Iterable[dict]) -> None:
    rows = list(rows)
    if not rows:
        raise ValueError("cannot write an empty CSV")
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = list(rows[0])
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def _plot_style() -> None:
    plt.rcParams.update(
        {
            "figure.dpi": 120,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": True,
            "grid.alpha": 0.25,
            "font.size": 10,
        }
    )


def generate_veritasium(output_dir: Path) -> dict[str, object]:
    """Generate the analytical + Monte Carlo research-reliability package."""
    output_dir.mkdir(parents=True, exist_ok=True)
    prior_values = np.array([0.01, 0.03, 0.05, 0.10, 0.20, 0.40, 0.60, 0.80])
    baseline_rows = parameter_sweep(prior_values, power=0.80)
    _write_csv(output_dir / "veritasium_reliability_sweep.csv", baseline_rows)

    program_rows = []
    for m in [1, 2, 5, 10, 20, 50]:
        metrics = multiple_testing_metrics(0.10, 0.05, 0.80, m)
        program_rows.append(metrics)
    _write_csv(output_dir / "veritasium_multiple_testing_sweep.csv", program_rows)

    scenario = PublicationBiasScenario(0.10, 0.05, 0.80)
    monte_carlo = scenario.simulate(n_studies=200_000, seed=20260817)
    program_check = simulate_multiple_testing(
        0.10, 0.05, 0.80, hypotheses_per_program=10, n_programs=200_000, seed=20260818
    )

    _plot_style()
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), constrained_layout=True)
    axes[0].plot(prior_values, [r["fdr"] for r in baseline_rows], "o-", label="FDR")
    axes[0].plot(prior_values, [r["replication_rate"] for r in baseline_rows], "o-", label="replication")
    axes[0].set_xscale("log")
    axes[0].set_ylim(0, 1)
    axes[0].set_xlabel("Prior probability a hypothesis is true")
    axes[0].set_ylabel("Probability")
    axes[0].set_title("One hypothesis: selection changes what is seen")
    axes[0].legend(frameon=False)

    m_values = np.array([r["hypotheses_per_program"] for r in program_rows])
    axes[1].plot(m_values, [r["program_false_publication_rate"] for r in program_rows], "o-", color="#c44e52")
    axes[1].set_xscale("log")
    axes[1].set_ylim(0, 1)
    axes[1].set_xlabel("Independent hypotheses in a research program")
    axes[1].set_ylabel("False-only published-program rate")
    axes[1].set_title("Program-level multiple testing")
    fig.suptitle("Veritasium twin: reliability is a sensitivity surface, not one number", fontsize=13)
    fig.savefig(output_dir / "veritasium_reliability_explorer.png", bbox_inches="tight")
    plt.close(fig)

    return {
        "baseline": monte_carlo,
        "multiple_testing_check": program_check,
        "files": [
            "veritasium_reliability_sweep.csv",
            "veritasium_multiple_testing_sweep.csv",
            "veritasium_reliability_explorer.png",
        ],
    }


def generate_nilered(output_dir: Path) -> dict[str, object]:
    """Generate the 0-D period analysis and 1-D spatial wave-field package."""
    output_dir.mkdir(parents=True, exist_ok=True)
    kinetics = OregonatorParameters()
    well_mixed = simulate_oregonator(kinetics)
    spatial = simulate_oregonator_1d(SpatialOregonatorParameters(kinetics=kinetics))
    state = spatial["state"]
    rows = []
    for time_index, time in enumerate(spatial["time"]):
        for position_index, position in enumerate(spatial["position"]):
            rows.append(
                {
                    "time": float(time),
                    "position": float(position),
                    "x": float(state[0, position_index, time_index]),
                    "y": float(state[1, position_index, time_index]),
                    "z": float(state[2, position_index, time_index]),
                }
            )
    _write_csv(output_dir / "nilered_oregonator_spatial.csv", rows)

    _plot_style()
    fig, axes = plt.subplots(2, 1, figsize=(11, 7.5), constrained_layout=True)
    axes[0].plot(well_mixed["time"], well_mixed["state"][0], color="#4c72b0", lw=1.2)
    axes[0].set_xlabel("Dimensionless time")
    axes[0].set_ylabel("x")
    axes[0].set_title(
        f"Well-mixed oscillator: period = {well_mixed['mean_period']:.3f} ± {well_mixed['period_std']:.3f}"
    )
    image = axes[1].pcolormesh(
        spatial["time"], spatial["position"], state[0], shading="auto", cmap="magma"
    )
    axes[1].set_xlabel("Dimensionless time")
    axes[1].set_ylabel("1-D position")
    axes[1].set_title(
        f"Spatial extension: max x-field standard deviation = {spatial['max_spatial_std']:.3f}"
    )
    fig.colorbar(image, ax=axes[1], label="x concentration proxy")
    fig.suptitle("NileRed twin: from color oscillation to a testable spatial model", fontsize=13)
    fig.savefig(output_dir / "nilered_oregonator_spatial.png", bbox_inches="tight")
    plt.close(fig)

    return {
        "well_mixed": {
            "peak_count": well_mixed["peak_count"],
            "mean_period": well_mixed["mean_period"],
            "period_std": well_mixed["period_std"],
        },
        "spatial": {
            "solver_success": spatial["solver_success"],
            "max_spatial_std": spatial["max_spatial_std"],
            "final_spatial_std": spatial["final_spatial_std"],
        },
        "files": ["nilered_oregonator_spatial.csv", "nilered_oregonator_spatial.png"],
    }


def generate_all(output_dir: Path) -> dict[str, object]:
    """Generate all release outputs and a machine-readable manifest."""
    result = {
        "release_version": VERSION,
        "veritasium": generate_veritasium(output_dir),
        "nilered": generate_nilered(output_dir),
    }
    manifest = output_dir / "release_manifest.json"
    manifest.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    return result


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate Creator Virtual Research Twins outputs")
    parser.add_argument("command", choices=["all", "veritasium", "nilered"])
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "all":
        result = generate_all(args.output_dir)
    elif args.command == "veritasium":
        result = generate_veritasium(args.output_dir)
    else:
        result = generate_nilered(args.output_dir)
    print(json.dumps(result, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
