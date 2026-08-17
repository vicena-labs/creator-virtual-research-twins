# NileRed: a safe kinetics companion

**Source:** [Recreating one of the weirdest reactions](https://www.youtube.com/watch?v=LL3kVtc-4vY)

## Why this deserves creator time

The first release added a normalized Oregonator oscillator to the visual
chemistry. Release 0.2 adds a lightweight spatial extension and a data path: an
anonymized time/brightness trace can be compared with the model without sharing
a recipe or laboratory details.

## Included analyses

- normalized reduced Oregonator equations;
- stable-limit-cycle detection and period estimates;
- parameter sweep showing how q changes the dimensionless period;
- 1-D reaction-diffusion extension with no-flux boundaries;
- spatial transient heatmap and machine-readable field data;
- explicit calibration boundary: x is a dimensionless concentration proxy, not
  a calibrated RGB or wavelength signal.

## Included baseline outputs

For epsilon = 0.01, q = 0.002, f = 1.4, the well-mixed model detects 14
post-transient peaks with mean dimensionless period **10.5346** and standard
deviation **0.00499**. The spatial setup resolves a transient with maximum
x-field spatial standard deviation **0.214** and ends nearly homogeneous in the
included parameterization.

The last point matters: this is a testable mathematical extension, not a claim
that the video has been reconstructed or that a spatial wave persists under
laboratory conditions.

## The useful next experiment

If the creator is interested, provide an anonymized CSV containing time and a
brightness/intensity proxy. The next release can estimate period, compare phase
and waveform shape, and report where the abstract model fails. The package does
not include reagent identities, quantities, preparation, heating, mixing, or
waste instructions.
