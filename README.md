# The Resonating Self: Online Supplement

DOI: [10.5281/zenodo.25685790](https://doi.org/10.5281/zenodo.25685790)

Online supplement to the doctoral thesis *The Resonating Self* by Edward F. Hillenaar (ORCID [0000-0001-7369-1242](https://orcid.org/0000-0001-7369-1242)), on the Resonance Theory of Consciousness (RTC). References to chapters, sections and figures "of the book" are to that thesis.

## Contents

| Part | Subject |
|:--|:--|
| [Supplement A](supplement/supplement-A-formalism-and-simulations.md) | The model: threshold, time of formation, exhaustion and self-support, the measures *C* and *H*, constants of the simulations, calculation for the dream study |
| [Supplement B](supplement/supplement-B-godel.md) | Gödel's incompleteness theorems read through the analogy model |
| [Supplement C](supplement/supplement-C-sources.md) | Passages from Plato, Proclus and Grimes behind the analogy model |
| [Supplement D](supplement/supplement-D-analogy-metaphor-diagnostic.md) | Coding protocol, placement of theories on the cube, contested cases, design for repetition |
| [Supplement E](supplement/supplement-E-simulation-figures.md) | Figures of simulations S1 to S17 |

The folder `pdf` holds the same texts as PDF, which is the better form for reading the formulas. The folder `simulations` holds the programmes, their figures and their printed output.

## Running the simulations

Python 3.11 or later, with the packages in `requirements.txt`; for S1 also R (4.1 or later) with ggplot2 and patchwork.

```
pip install -r requirements.txt
cd simulations/07_self_and_loop
python simulation.py
python figures.py
```

In `04_threshold_unison_release` the first command is `python simulation.py 1 2 3`. In `10_supplement_A` run `calculations.py` and `figure_A_1.py`. Each folder takes between a few seconds and two minutes. The seeds of the random numbers are fixed. The figures use the typeface Source Serif 4 if it is installed in `~/.fonts`, and otherwise the default. Some scripts also draw schematic figures (`schematic_*.png`) that are not part of this supplement.

| Folder | Simulations |
|:--|:--|
| `01_percepts_and_clock_time` | S1 |
| `02_outer_and_inner_resonance` | S2 |
| `03_formation_and_succession` | S3 |
| `04_threshold_unison_release` | Figures 9.1 and 9.2 of the book, S4 |
| `05_quality_map` | S5; Figure 10.1 of the book |
| `06_lasting_fields_sharing` | S6, S7, S8 |
| `07_self_and_loop` | S9, S10, S11; Figure 11.1 of the book |
| `08_two_darts` | S12, S13 |
| `09_predictions` | S14, S15, S16, S17 |
| `10_supplement_A` | Figure A.1 and the numbers in Supplement A |
| `11_supplement_B_and_C` | Figures B.1, C.1, C.2 |

## What this is not

All constants were chosen by hand. The simulations illustrate a model. They contain no neural, behavioural or clinical data and no data from persons, and they are not evidence that brains work in this way.

## Licence

Texts and figures: Creative Commons Attribution 4.0 International (`LICENSE`). Programmes: MIT (`LICENSE-CODE`). Short quotations from other authors remain subject to the rights of their holders.

## Citation

Hillenaar, E. F. (2026). *The resonating self: Online supplement*. Zenodo. https://doi.org/10.5281/zenodo.25685790

This DOI always leads to the latest version. Version 1.0.0 has a DOI of its own: https://doi.org/10.5281/zenodo.25685791. See also `CITATION.cff`.
