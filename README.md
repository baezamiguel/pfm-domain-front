# Lamellae can guide domain fronts in PZT

Challenge 2.1, Machine Learning for Microscopy Hackathon 3.

**Authors:** Miguel Baeza Sánchez, Carmen Vidal Amorós, Jesús Ortiz Perona, José Francisco Cánovas 
Cerezo, Luís Álvarez Mira, Jorge Reig Calatayud  (University of Alicante)

In two of three PZT series, domain fronts advance 2 to 3 times more readily along ferroelastic lamellae than across them. Reaching that result meant checking the data first: one recorded microscope setting reverses the sign of 23 of the 80 DD frames. This repository finds and corrects that change, runs the lamella test, and predicts where the HH front goes next.

![DD phase offset](results/DD_summary.png)

## Results

- **DD, frame 57:** the phase offset goes from +90° to −90°. With the starter notebook's method, the last frame is 96% switched as recorded and 4% with the offset corrected.
- **PFM Guard:** found 120 of 120 injected sign flips and 113 of 120 uniform offsets at 40% of the typical signal. At 10% it found only 36 of 120.
- **HH, lamellae:** at matched local shape, the front is 3.0 times more likely to advance along the lamellae than across them (95% interval 2.1 to 4.2; at most 1.5 with shifted topography).
- **CC, lamellae:** the same test on frames 0–38 gives 2.6 (2.1 to 3.0; at most 1.9 shifted), or 1.9 to 2.6 as the zero level varies.
- **HH, kinetics:** a creep law whose rate also falls with the remaining area fits the area within about 0.3 µm². The data do not fix the creep exponent: 0.25 to 2 fit almost equally well.
- **HH, forecast:** trained on frames 0–19, the model overlaps the measured change at frame 38 by 0.54. Without topography the overlap is 0.42; uniform shrinking gives 0.39.

![HH forecast](results/HH_summary.png)

## Run it

1. Download the three archives from [Zenodo](https://doi.org/10.5281/zenodo.23320089) into one folder. You can leave them zipped.
2. Install the packages (tested with Python 3.13): `pip install -r requirements.txt`
3. Run everything, about 6 minutes on 2 CPU cores: `python run_all.py PATH_TO_DATA output`

To check only one series: `python src/pfm_guard.py FOLDER_WITH_IBW_FILES PREFIX`

To try other bias curves, open `demo/index.html` in a browser.

## Where things are

| File | What it does |
|---|---|
| `src/pfm_guard.py` | Flags setting changes, sign inversions and uniform background; corrects the sign |
| `src/guard_test.py` | Tests PFM Guard with injected faults |
| `src/lamella_test.py` | Front motion along and across the lamellae |
| `src/cc_replication.py` | The same test in CC, with several zero levels |
| `src/creep_exponent.py` | Creep law and how well the data fix its exponent |
| `src/front_model.py`, `src/hybrid_model.py` | Learned front model and kinetic rate law |
| `src/blind_test.py` | Forecast of frames 20–38 and baselines |
| `src/confidence.py` | Switching probabilities and their calibration |
| `results/run_log.txt` | Output of a full run |

## Limits

- The forecast rests on one 39-frame series. Training never used frames 20–38, but we had explored the full video before choosing the model's inputs.
- The lamella effect does not repeat in the corrected DD series (ratio 1.1, 0.9 to 1.5). We cannot yet say whether it is absent there or hidden by background.
- PFM Guard corrects sign but only flags background. Its thresholds were set by hand and checked on these three series.
- The model is overconfident: where it says 95%, 82% of the points switched. Logistic and isotonic corrections learned from frames 0–19 made it worse.
- Bias and time rise together in HH, so the rate-law parameters are not material constants. The demo's what-if results have not been tested by experiment.

## Credits

Data: Roger Proksch, [doi.org/10.5281/zenodo.23320089](https://doi.org/10.5281/zenodo.23320089), CC BY 4.0. Earlier work on pinning by ferroelastic walls: [Liu et al. (2021)](https://doi.org/10.1002/adma.202103680). Analysis code prepared with Claude (Anthropic).
