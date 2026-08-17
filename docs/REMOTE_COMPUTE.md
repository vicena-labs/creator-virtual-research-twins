# Remote-compute routing

## Decision made for this release

No remote job was submitted.

The Veritasium model is a lightweight statistical Monte Carlo/analytical calculation. The NileRed model is a reduced, normalized ordinary-differential-equation kinetics demonstration. Neither maps to the currently documented Vicena Compute managed environments for CFD, optics, circuits, TCAD, or RTL, and Rowan molecular-modeling workflows are not scientifically appropriate substitutes for either model.

The notebooks were executed locally in Vicena Science Computer, with reusable model logic extracted into `src/creator_twins/` and checked by tests.

## Future appropriate escalation

A future request could justify managed compute if it supplies a validated scientific target, for example:

- a calibrated reaction-diffusion model with spatial data and a registered simulation route;
- a large uncertainty or hierarchical model that exceeds local resource limits.

That would require a new routing review, explicit inputs, and a budget/runtime boundary. This repository does not silently relabel local execution as Vicena Compute.
