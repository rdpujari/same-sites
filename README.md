# Same Sites

**A smoothed STEM image can pass the detection test and still lose atomic spacings. Part of that loss comes from where a fixed peak cutoff lands after filtering.**

Rohitdutt Pujari · FAU Erlangen · solo student entry · Microscopy Hackathon 3, [challenge 1.18](https://github.com/DL4EM/michack3-trustworthy-atoms) · December 2026 · [two-page summary (PDF)](docs/Summary.pdf)

![Three panels. A: frame 4 raw and after the starter's smoothing, with the seven lost spacings in orange and the six that return when filtering first circled. B: measurable reference spacings against the peak cutoff for raw and smoothed images over ten frames. C: recovered against imposed displacement in simulated SrTiO3 at 3.1 nm.](docs/hero.png)

## The finding

On ten experimental images every smoothed frame passed the F1 test. Smoothing also moved the spacings closer to the fitted references: the mean absolute difference fell from 0.374 to 0.222 px on the 450 pairs measurable both ways. Yet 32 of the 482 spacings measurable on the raw images lost an endpoint, so 455 of 514 reference spacings stayed measurable against 482 before. Agreement and coverage have to be read together. On experimental images these figures are agreement with fitted references. They do not measure absolute accuracy.

Part of the loss is a cutoff effect. The starter scales the raw image and then filters it, so its 0.25 cutoff stays on the unfiltered scale. Filtering first gives the starter's detections, to within 10⁻⁹ px, at another cutoff that can be computed from the image alone: about 0.22 on the ten frames and 0.28 to 0.30 on three other experimental data sets. On the ten frames 19 of the 32 lost spacings return when the image is filtered first. On the Wei images none do. Filtering first is therefore not a general remedy. What carries over is to state the cutoff on the filtered scale for each data set.

In multislice simulation of SrTiO₃ with thermal motion, a Ti-only shift of 10 pm reads 0.78 of its size at 3.1 nm and 0.61 to 0.71 from 6 to 25 nm, because oxygen shares the projected column. Ti and O moved together read back within 1.3%.

## Results

| Question | Result | Outcome | Study |
|---|---|---|---|
| Does smoothing lose measurements that detection scores hide? | 32 of 482 spacings lost on ten frames that all pass F1 | Supported | [evidence-118](studies/evidence-118/README.md), [benchmark](docs/Benchmark.md) |
| Is filtering first the starter at another cutoff? | Identical detections in 10 of 10 frames, 94 of 94 Wei images, 525 of 525 repeated-scan frames and 4,832 of 4,842 synthetic images | Supported | [rule-118](studies/rule-118/README.md), [equivalence-118](studies/equivalence-118/README.md) |
| Can that recover lost spacings without labels? | Returned spacings were real 36% of the time on synthetic images, against a 90% bar | Failed its registered rule | [rule-118](studies/rule-118/README.md) |
| Is a Ti displacement read back in full? | 0.78 at 3.1 nm, 0.61 to 0.71 beyond. The whole column reads within 1.3% | Supported in simulation. The phonon convergence rule was missed narrowly | [physics-118](studies/physics-118/README.md), [convergence-118](studies/convergence-118/README.md) |
| Does focus change that reading? | 0.58 at −4 nm to 0.89 at +4 nm defocus, at 3.1 nm | Yes | [convergence-118](studies/convergence-118/README.md) |
| Can spurious spacings be flagged without labels? | On repeated scans, 98.4% of real spacings kept and 97.0% of spurious ones cleared at the starter's cutoff. 64.0% cleared at a raised cutoff, against a bar of 80% | Passed, then failed under stress | [repeat-118](studies/repeat-118/README.md) |
| Does that score rank the spacings that stay measurable? | On 4,558 measurable spacings, error across rejection levels was 7.5% lower than with the starter's confidence and 4.0% lower than with the cutoff margin, against a 5% bar. On real spacings alone it ranks error only weakly | Met against the confidence, missed against the margin | [ranking-118](studies/ranking-118/README.md) |
| Does it rank spacings on the ten experimental frames? | The registered rule was met, but a later check traced the result to the image border, where the fitted references stop. On 306 interior spacings the score is 4.3% below the confidence, interval includes zero | Met as registered, not claimed | [ranking-frames-118](studies/ranking-frames-118/README.md) |
| Does a learned trust score beat simple baselines? | 30.53 real spacings per 100 calls against 28.06 for a count difference | Short of the 3-point rule | [trust-118](studies/trust-118/README.md) |
| Do median or Wiener filters do better? | Both missed the registered criterion | No | [denoisers-118](studies/denoisers-118/README.md) |
| Does a 90% error radius transfer to another acquisition? | It covered 69.8% | No | [acquisition-check](studies/acquisition-check/README.md) |

Every result, with the full list of what failed, is in [Findings in full](docs/Findings.md).

## Run it

The checks need no network, GPU or abTEM. They were run on Python 3.14 with the pinned packages.

```sh
pip install -r requirements.txt
python verify.py
```

`verify.py` runs ten checks in about eight minutes. They verify 494 archived file hashes and rebuild the tables behind the numbers above from saved files. Several compare the rebuilt tables byte for byte, so they can fail with other NumPy or SciPy versions.

[Results.ipynb](Results.ipynb) is an executed notebook with the main tables and figures of the 16 and 17 December studies. It reads the saved result files and checks each headline number. The baseline evaluation has [its own notebook](studies/benchmark/evidence/atoms/Same%20Sites.ipynb).

The app pins newer packages and is best installed in its own environment:

```sh
pip install -r studies/app-118/requirements.txt
streamlit run studies/app-118/app.py
```

It loads the ten experimental frames or an uploaded image and shows the equivalent cutoff, the state of each spacing, the cutoff sweep and a bound on a measured displacement. [All checks](docs/Verify.md) · [Repeat inference and scoring](docs/Reproduce.md) · [App guide](studies/app-118/README.md)

## Limits

- Experimental results are agreement with fitted references. Only the simulations have known positions.
- Ten experimental frames carry the headline. The cutoff finding was checked on three more experimental data sets.
- The displacement result is simulation only, for one material, one zone axis and one set of optics.
- No method here beats the starter by a rule set in advance. The contribution is a diagnosis and an audit tool.
- A protocol lock is my own record of the order of work. It cannot be checked independently.

## What is in the repository

| Path | Contents |
|---|---|
| [`studies/`](studies/README.md) | One folder per study, with an index of questions and outcomes |
| [`docs/`](docs/Findings.md) | Findings in full, the archived benchmark, timeline, reproduction notes and figure sources |
| `verify.py`, `check.py` | The offline checks |
| `requirements.txt` | Pinned packages for the checks. The app has its own list |
| [`NOTICE.md`](NOTICE.md), [`RELEASE.md`](RELEASE.md) | Third-party licences, and what changed for this release |

A first evaluation ran on 14 and 15 December before the launch and is disclosed as prior work. See the [timeline](docs/Timeline.md). Frames are numbered from 1 here. The archived benchmark counts from 0.

## Licence, data and contributions

Original code is under the [MIT licence](LICENSE). Third-party code, data and images keep their own licences, listed in [NOTICE.md](NOTICE.md). To cite this work, use [CITATION.cff](CITATION.cff).

The [starter](studies/benchmark/evidence/atoms/upstream/LICENSE) supplies the baseline and scoring rules. The figures adapt [ParticleLocSeg](https://doi.org/10.5281/zenodo.10887716) images through rescaling, smoothing and overlays under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The first SrTiO₃ stack is from [Vasudevan and Duscher](https://zenodo.org/records/8190744) and the Sm-BFO images are from [Ghosh et al.](https://doi.org/10.5281/zenodo.4555979), both under CC BY 4.0. The 500-frame series and the repeated-scan series are from [Zhang et al.](https://doi.org/10.18126/1H93-N56I). The 94 fields in the pair, neighbour and identity studies are from [Wei et al.](https://doi.org/10.18126/E73H-3W6N). See [data, model and licence notes](studies/identity/Data.md) and [the pretrained detector study](studies/benchmark/study/README.md).

This is a solo entry. The challenge lead confirmed the direction was in scope and asked for the evidence figures and for the wording "agreement with fitted references". The work and its errors are mine.

AI assistance. Codex wrote substantial code, ran analyses and prepared materials for the archived benchmark. Claude Fable 5.2 reviewed selected evidence, designs and documentation there, and wrote code, ran analyses and drafted text for the 16 and 17 December studies under my direction. Its initial review excluded the assignment audit. ElevenLabs George narrated the video with Eleven v4.
