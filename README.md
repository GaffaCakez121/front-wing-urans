# Three-element front wing in ground effect

[Read the nine-page paper](study.pdf) · [Watch the CFD visualisation](assets/wing-flow.mp4) · [Five-mesh comparison](results/mesh-results.csv) · [Hypercore timings](results/scaling.csv)

[![Mean speed field and recorded drag history](assets/cover.jpg)](assets/wing-flow.mp4)

I studied how local mesh resolution affects the forces on an inverted three-element section. OpenFOAM v2512 solved the two-dimensional incompressible SST URANS equations with a 40 m/s inlet and moving road. The minimum clearance is 60 mm and the reference chord is 500 mm. The last flap is set at 26°.

## Why total drag can mislead

The 98,555-cell mesh gives a drag coefficient 10.36% above the finest reference. On 150,827 cells that difference grows to 18.65%. The first grid predicts less flap drag, partly cancelling the main-element discrepancy. Mean component loads and individual pressure snapshots are reported separately. The five-grid comparison covers 212.503–250.003 ms. Differences include changes in local spacing and timestep.

The film uses a fixed ParaView export of mean velocity and pressure on the 237,507-cell grid. Tracers follow the sampled mean field using midpoint integration. The live readouts replay recorded force samples from 250.006 to 300.178 ms. The speed and pressure scales saturate at the marked limits.

## Fixed-work benchmark

| Hypercore ranks | Seconds over steps 51–570 | ms per step | Relative speed | Solver core-hours per 1,000 steps | Total pilot vCPU-hours |
|---:|---:|---:|---:|---:|---:|
| 8 | 62 | 119.23 | 1.00× | 0.265 | 1.304 |
| 16 | 24 | 46.15 | 2.58× | 0.205 | 1.676 |
| 32 | 16 | 30.77 | 3.88× | 0.274 | 3.298 |

All three started from 164.4386375 ms with a 0.4625 µs step. ClockTime at step 50 was subtracted from step 570. The new pilots suppressed final field writes and reconstruction. The earlier eight-rank timing window ends before its first field write. The last shared recorded force sample is at 164.702725 ms. A single pilot per configuration and whole-second clocks limit precision. The fastest measured solver used 32 ranks. Sixteen used the fewest core-hours per simulated step. Platform totals include machine setup and shutdown.

## Reproduce the checks

Run `python results/check.py` from this directory with Python 3 for the force balance, grid differences and timing checks. Run `python verify.py` with NumPy for the earlier ten windows and short timestep comparisons. The public files contain summaries and numerical dictionaries. A full rerun also requires the original mesh and restart fields.

- [Component windows](results/component-loads.csv) use positive downforce. [Surface snapshots](results/forces.csv) give pressure and viscous contributions.
- [Mesh spacing](results/spacing.csv), [wall resolution](results/wall-spacing.csv) and [wake profiles](results/wake-probes.csv) support the field analysis.
- [Original force history](loads.csv) ends at 155.196 ms. The root timestep files use signed lift.
- The 197,127-cell refinement and reduced-step 150k repeat were still in progress at the report cut-off. This is a numerical sensitivity study. No claim of grid independence, experimental validation or full-car performance is made.
