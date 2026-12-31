# FFT Variant Scorer — Public Release

A **signal-processing calculator** for protein sequences.

Given a protein sequence and a variant (missense, truncation, or deletion), the tool returns **one number in degrees** — the angular distance between the Fourier magnitude spectra of the wild-type and variant hydrophobicity signals. That is all it returns. No band. No verdict. No classification. No clinical interpretation.

- **Input:** protein sequence + variant description
- **Output:** one number (degrees)
- **Dependencies:** `numpy` only
- **Training data:** none
- **Databases at runtime:** none
- **Deterministic:** same input → same output

## Authorship

- **Principal research programme:** Trinity Systems / Interactions Psychology Pty Ltd (ACN 656 462 403).
- **Author / researcher:** Miguel Cayazaya, psychologist — not a medical doctor, not a cardiologist, not a clinical geneticist.
- **AI tools used as coding and writing assistants:** Claude (Anthropic) and others. No AI system designed the method, signed off any result, or provided any clinical interpretation.
- **Method originally developed:** 2025.
- **First written up and released:** 2026.

## What this is

A mathematical tool. It computes a single distance in degrees between two Fourier spectra. The accompanying paper (`paper/`) reports a statistical finding on a public dataset: in 52,555 ClinVar missense variants across 69 cardiac genes, variants labelled pathogenic in that dataset had, on average, a larger FFT angular distance than variants labelled benign (pathogenic mean 1.47°, benign mean 0.71°, AUC 0.678, p = 6.92 × 10⁻⁷⁹, Mann–Whitney U).

That is a **population-level statistical observation on a labelled dataset**, reported as a research finding. It is **not** a claim about any individual variant, and the tool does not translate a number into a verdict.

## What this is NOT

- **Not a medical device.** See `DISCLAIMER.md`.
- **Not a diagnostic tool.** The output is a number in degrees, nothing more.
- **Not a pathogenicity predictor.** The research finding reported in the paper describes group behaviour in a dataset, not the status of any single variant.
- **Not trained on labels.** Deterministic analytic method.
- **Not validated at scale for frameshift or splice variants.** The ALMS1 example is one retrospective case, not a benchmark.

## Files

```
FFT_PUBLIC_RELEASE/
├── README.md                              # this file
├── DISCLAIMER.md                          # legal scope, Australian law
├── LICENSE_RESEARCH.txt                   # PolyForm Noncommercial 1.0.0
├── LICENSE_COMMERCIAL.md                  # commercial terms, up to $1M AUD
├── paper/
│   └── FFT_SCALE_VALIDATION_PAPER.md
├── tool/
│   ├── fft_variant_scorer.py              # the calculator (numpy only)
│   └── requirements.txt
├── data/
│   └── gene_summary_statistics.csv        # per-gene summary (42 genes shown)
├── examples/
│   └── alms1_example.py                   # ALMS1 worked example
└── prior_art/
    └── NOTES.md                           # prior work and what is novel here
```

## Quick start

```powershell
cd FFT_PUBLIC_RELEASE\tool
pip install numpy
python fft_variant_scorer.py --fasta protein.fasta --position 42 --alt R
```

Output:

```
Wild-type length : 1234
Variant          : missense p.42R
FFT angular dev. : 2.3421 deg

This number is a mathematical distance between two Fourier spectra.
It carries no band, no verdict, no classification.
NOT A DIAGNOSIS. NOT A MEDICAL DEVICE. See DISCLAIMER.md.
```

## Licensing

Dual-licensed — pick the one that fits your use:

- **Research / academic / non-profit / personal use:**
  Free under **PolyForm Noncommercial License 1.0.0** (`LICENSE_RESEARCH.txt`).
  Covers universities, public hospitals (for research only, not clinical deployment), charities, and individual researchers.

- **Commercial use** (products, services, clinical deployment, enterprise pipelines):
  Requires a paid commercial licence from **Interactions Psychology Pty Ltd** (ACN 656 462 403).
  Scaled fees up to **AUD $1,000,000** depending on deployment scope and sector.
  See `LICENSE_COMMERCIAL.md` and contact the author.

## Contact

**Miguel Cayazaya**
Interactions Psychology Pty Ltd
Melbourne, Australia
miguelcayazaya@gmail.com

© 2026 Miguel Cayazaya. All rights reserved.
