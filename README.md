# Front Wing aerofoil study

<!-- navigation -->
[Interactive case study](https://javidgaffar.com/#frontwing) · [Full portfolio PDF](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf) · [All eight projects](https://github.com/javidgaffar)
<!-- /navigation -->

[Portfolio pages 2–13](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=2) · [Read the nine-page paper](study.pdf) · [Watch the CFD visualisation](assets/wing-flow.mp4) · [Five-mesh comparison](results/mesh-results.csv) · [Hypercore timings](results/scaling.csv)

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

## Follow-up studies

The reduced-timestep and 197,127-cell cases both reached 0.250003 s. I ran a compressible simulation on the same 237,507-cell wing mesh. The mean drag coefficient changed from 0.2292 to 0.2499 between the last two complete chord passages. Mean downforce fell 12.0% over the same interval. OpenFOAM corrected two small negative values of turbulent kinetic energy. I would check the affected cells and compare settled averages before attributing a drag difference to compressibility. [Compressible load windows](results/96797-windows.csv)

For a separate two-element wing, I compared the wake with measurements by Zhang and Zerihan. At 30 m/s, the simulation covered 5.48 chord passages. At the published wake location, the mean velocity ratio shifted from 0.495 to 0.366 between passages four and five. The experimental minimum was 0.41. The run reached its time limit before the sixth passage finished. The changing wake position makes it too early to claim agreement. [Reference loads](results/96793-windows.csv) · [Wake profiles](results/96793-wake.csv) · [Comparison on page 11](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=11)

## Local computing and high-performance computing

I compared a four-process local OpenFOAM run with parallel cloud tests on the same 237,507-cell wing. Locally, 533 steps took 372 seconds around the same point in the flow history. That works out to about 363 seconds for 520 steps. On 16 cloud processes the solver took 24 seconds, roughly 15 times faster. The local interval includes production overhead, so this is an indicative comparison.

Doubling the cloud process count from 16 to 32 saved eight solver seconds. Once machine startup and shutdown were included, the difference was only six seconds (377 versus 371). The larger job used 3.298 vCPU-hours against 1.676. I chose 16 processes for the follow-up studies to make the trial hours go further.

[Local timing samples](results/local-timing.csv) · [Cloud timings](results/scaling.csv) · [Performance analysis](https://javidgaffar.com/Javid-Gaffar-Engineering-Portfolio.pdf#page=13)

### Reproducibility across machines

I stopped the local baseline at 249.131 ms and compared 15,839 matching samples from 212.504 to 249.130 ms. On the same 237,507-cell mesh, the mean drag coefficient was 0.1391570 locally and 0.1391577 on eight cloud processes. The differences in mean drag, downforce and pitching moment were 0.00052%, 0.00058% and 0.00040% respectively. This checks numerical reproducibility across machines. Experimental accuracy needs a separate test.

[Matched time interval, averages and maximum differences](results/local-cloud.csv)
