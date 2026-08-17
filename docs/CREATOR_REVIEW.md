# Creator review packet

This is designed to make a creator's time valuable. The first review should be a
scientific critique, not a product demo and not a request for promotion.

## A 10-minute path

1. Open `outputs/veritasium_reliability_explorer.png` and ask: **which assumption
   would you change first—prior plausibility, power, alpha, or search breadth?**
2. Open `outputs/veritasium_multiple_testing_sweep.csv` and inspect the explicit
   program-level definition: one focal claim plus additional null search degrees
   of freedom.
3. Open `outputs/nilered_oregonator_spatial.png` and ask: **does a spatial
   transient add explanatory value to the visual, or does it overinterpret the
   video?**
4. If either model is worth pursuing, the creator supplies one correction or
   one anonymized data trace. Vicena then returns a calibrated comparison and
   keeps the assumptions visible.

Everything else—simulation, plots, CSVs, tests, and the release manifest—is
already reproducible with:

```bash
creator-twin all --output-dir outputs
```

## The two high-value questions

### For Veritasium

- Which parameterization best represents the argument in the episode?
- Should the next version model researcher degrees of freedom, selective
  reporting, heterogeneous power, or replication incentives?

The current extension shows that, under the stated toy assumptions, a 10-result
program with a 10% focal prior can have an 82.2% false-only published-program
rate, versus 36.0% for the single-hypothesis baseline. This is a sensitivity
result, not a measurement of science.

### For NileRed

- Is the observed video signal better represented as a well-mixed oscillation,
  a spatial transient, or a coupled optical/chemical measurement?
- Can the creator share a time/brightness trace with no recipe or private
  laboratory details?

The current spatial extension is dimensionless and safe. It shows a resolved
transient (maximum x-field spatial standard deviation 0.214) but ends nearly
homogeneous in the included setup. That distinction is useful: it tells us what
must be calibrated rather than pretending the model is already a faithful
reconstruction.

## Collaboration boundary

The suggested contribution is **critique, parameter choice, or anonymized data**.
The repository does not ask for endorsement, does not copy video footage, and
does not include reagent identities, quantities, preparation, heating, mixing,
or waste instructions.
