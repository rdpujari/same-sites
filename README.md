# Same Sites

**A smoothed STEM image can pass the detection test and still lose atomic spacings. Part of that loss comes from where a fixed peak cutoff lands after filtering.**

Rohitdutt Pujari · FAU Erlangen · Microscopy Hackathon 3, [challenge 1.18](https://github.com/DL4EM/michack3-trustworthy-atoms)

**Start here:** [project page](https://rdpujari.github.io/same-sites/) · [results notebook](Results.ipynb) · [report (PDF)](docs/Summary.pdf) · [findings in full](docs/Findings.md)

![Three panels. A: frame 4 raw and after the starter's smoothing, with the seven lost spacings in orange and the six that return when filtering first circled. B: measurable reference spacings against the peak cutoff for raw and smoothed images over ten frames. C: recovered against imposed displacement in simulated SrTiO3 at 3.1 nm.](docs/hero.png)

## The finding

On ten experimental images every smoothed frame passed the F1 test. Smoothing also moved the spacings closer to the fitted references: the mean absolute difference fell from 0.374 to 0.222 px on the 450 pairs measurable both ways. Yet 32 of the 482 spacings measurable on the raw images lost an endpoint. Agreement and coverage have to be read together.

Part of the loss is a cutoff effect. The starter scales the raw image and then filters it, so its 0.25 cutoff stays on the unfiltered scale. Filtering first gives the starter's detections at another cutoff that can be computed from the image alone: about 0.22 on the ten frames and 0.28 to 0.30 on three other experimental data sets. On the ten frames 19 of the 32 lost spacings return when the image is filtered first. On the Wei images none do, so filtering first is not a general remedy.

In multislice simulation of SrTiO₃ with thermal motion, a Ti-only shift of 10 pm reads 0.78 of its size at 3.1 nm, because oxygen shares the projected column. Ti and O moved together read back within 1.3%.

## Results

| Finding | Evidence | Study |
|---|---|---|
| Smoothing loses measurements that the detection score hides | 32 of 482 spacings lost on ten frames that all pass F1 | [evidence-118](studies/evidence-118/README.md), [benchmark](docs/Benchmark.md) |
| Filtering first is the starter at another cutoff, which the image alone gives | Identical detections in 10 of 10 frames, 94 of 94 Wei images, 525 of 525 repeated-scan frames and 4,832 of 4,842 synthetic images | [rule-118](studies/rule-118/README.md), [equivalence-118](studies/equivalence-118/README.md) |
| A Ti-only displacement is under-read in simulation. A whole-column one reads true | 0.78 at 3.1 nm and 0.61 to 0.71 beyond. The whole column reads within 1.3% | [physics-118](studies/physics-118/README.md), [convergence-118](studies/convergence-118/README.md) |
| Spurious spacings can be flagged without labels | On repeated scans, 98.4% of real spacings kept and 97.0% of spurious ones cleared at the starter's cutoff | [repeat-118](studies/repeat-118/README.md) |
| The cutoff effect can be audited on any image | An app shows the equivalent cutoff, the state of each spacing and the cutoff sweep | [app-118](studies/app-118/README.md) |

Some registered rules were missed. Among the studies above, median and Wiener filters did not beat Gaussian smoothing ([denoisers-118](studies/denoisers-118/README.md)). At a raised cutoff the label-free score cleared 64.0% of spurious spacings against a bar of 80%. The phonon convergence rule was missed narrowly. These and six more questions are in [Findings in full](docs/Findings.md) and the [study index](studies/README.md).

The equivalent cutoff needs only the image:

```python
import numpy as np
from scipy.ndimage import gaussian_filter

lo, hi = np.percentile(img, [1, 99])
lo2, hi2 = np.percentile(gaussian_filter(img, 1.0), [1, 99])
t_eq = (lo2 + 0.25 * (hi2 - lo2) - lo) / (hi - lo)   # the starter cutoff that matches filtering first
```

## Run it

[Results.ipynb](Results.ipynb) is an executed notebook that follows the challenge brief point by point: which methods preserve detection and position accuracy, where they fail, and whether confidence identifies the failures. It reads saved result files and checks each headline number, so it runs in seconds.

```sh
pip install -r requirements.txt
python verify.py
```

`verify.py` runs ten offline checks in about eight minutes. They verify 494 archived file hashes and rebuild the tables behind the numbers above. They need no network, GPU or abTEM. Several compare tables byte for byte, so they can fail with other NumPy or SciPy versions than the pinned ones (Python 3.14).

The audit app has its own environment:

```sh
pip install -r studies/app-118/requirements.txt
streamlit run studies/app-118/app.py
```

It loads the ten experimental frames or an uploaded image and shows the equivalent cutoff, the state of each spacing and the cutoff sweep. [All checks](docs/Verify.md) · [Repeat inference and scoring](docs/Reproduce.md) · [App guide](studies/app-118/README.md)

## Limits

- Experimental results are agreement with fitted references. Only the synthetic images and the simulations have known positions.
- Ten experimental frames carry the headline. The cutoff finding was checked on three more experimental data sets.
- The displacement result is simulation only, for one material, one zone axis and one set of optics.
- The contribution is a diagnosis and an audit tool. No method here beats the starter by a rule set in advance.
- A protocol lock is my own record of the order of work. It cannot be checked independently.

## Literature search

Three studies here trace to Valency MCP searches. A citation search returned Li et al., which led to the count-difference control in the benchmark. A search on repeated acquisitions returned Zhang et al., whose 500-frame SrTiO₃ series became the acquisition check. A search on statistical column detection returned Fatermans, Van Aert and den Dekker, whose comparison of models with different numbers of columns led to the evidence score in repeat-118. The calls and ranks are in [the search page](docs/Valency.md) and the [search record](docs/valency-searches.json).

## What is in the repository

| Path | Contents |
|---|---|
| [`Results.ipynb`](Results.ipynb) | The executed results notebook |
| [`studies/`](studies/README.md) | One folder per study, with an index of questions and outcomes |
| [`docs/`](docs/Findings.md) | The report, findings in full, the archived benchmark and reproduction notes |
| `verify.py`, `check.py`, `requirements.txt` | The offline checks and their pinned packages |
| [`NOTICE.md`](NOTICE.md), [`RELEASE.md`](RELEASE.md) | Third-party licences, and what changed for this release |

The baseline evaluation of the challenge task is archived in `studies/benchmark/` and summarised on [the benchmark page](docs/Benchmark.md). Its video and PDF carry earlier numbers than this page. Frames are numbered from 1 here. The archived benchmark counts from 0.

## Licence, data and contributions

Original code is under the [MIT licence](LICENSE). Third-party code, data and images keep their own licences, listed in [NOTICE.md](NOTICE.md). To cite this work, use [CITATION.cff](CITATION.cff).

The [starter](studies/benchmark/evidence/atoms/upstream/LICENSE) supplies the baseline and scoring rules. The figures adapt [ParticleLocSeg](https://doi.org/10.5281/zenodo.10887716) images through rescaling, smoothing and overlays under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The first SrTiO₃ stack is from [Vasudevan and Duscher](https://zenodo.org/records/8190744) and the Sm-BFO images are from [Ghosh et al.](https://doi.org/10.5281/zenodo.4555979), both under CC BY 4.0. The 500-frame series and the repeated-scan series are from [Zhang et al.](https://doi.org/10.18126/1H93-N56I). The 94 fields in the pair, neighbour and identity studies are from [Wei et al.](https://doi.org/10.18126/E73H-3W6N). See [data, model and licence notes](studies/identity/Data.md) and [the pretrained detector study](studies/benchmark/study/README.md).

This is a solo entry. The challenge lead confirmed the direction was in scope and asked for the evidence figures and for the wording "agreement with fitted references". The work and its errors are mine.
