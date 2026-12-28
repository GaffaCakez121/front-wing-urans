# Three-element front wing | Interim URANS baseline

I used a 0.50 m reference chord, 40 m/s inlet and a moving road. At 96.83 ms, pressure contributed −0.1160 and friction +0.0174 to main-plane drag. The flaps more than offset that forward component.

[Technical study, portfolio pages 2–5](study.pdf) · [Ten mean load windows](loads.csv)

![Three-element front wing | Interim URANS baseline](assets/front-wing-speed.png)

## Reading the data

The force histories use signed Cl while loads.csv reports downforce as −Cl. system/ contains the production numerical dictionaries, without a mesh or restart. base, plus25 and plus40 are short time-step checks.

## Scope and limitations

The last window ends at 155.196 ms. Only one operating point is shown. Road y+ and compressibility need separate checks.

## Reproduce the check

Compare time steps at matched times and check that element loads sum to the reported wing loads.

Run from the repository root with Python 3.10 or later.

```sh
python -m pip install -r requirements.txt
python verify.py
```
