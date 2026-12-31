# Prior Art Notes

## What exists in the literature (as of end-2026)

A targeted literature and GitHub search was performed in December 2026 for the exact combination of (a) one-dimensional FFT, (b) Kyte–Doolittle (or equivalent) hydrophobicity signal, and (c) missense variant pathogenicity prediction. **No published method or public code repository combines all three.** The pieces exist separately:

### The pieces that exist

- **FFT on protein hydrophobicity for protein-class classification (not variants).**
  Pintar et al. (2014), *"Prediction of protein allergenicity based on signal-processing bioinformatics approach"*, IEEE EMBC 2014. Encoded protein sequences with a hydrophobicity index and applied DFT to classify allergenic proteins (~87.65% accuracy). This is protein-level classification, not variant-level pathogenicity scoring.
  <https://doi.org/10.1109/EMBC.2014.6943714>

- **Fourier-based classification of protein secondary structure (not variants).**
  Hydrophobicity profiles decomposed by Fourier methods to classify α-helix / β-sheet / coil. Covers structure prediction, not variant effect.
  <https://www.sciencedirect.com/science/article/abs/pii/S0006291X17304084>

- **Hydrophobicity used as a feature in variant pathogenicity models — without FFT.**
  Example: a 35-feature model using `hydrophobicity_ref/alt/diff` (Kyte–Doolittle), side-chain volume, charge, polarity, and helix propensity. Trained on ~40,000 variants; reported AUC-ROC gain of 0.044 over AlphaMissense. This uses hydrophobicity as a scalar feature, not as a periodic signal decomposed by FFT.
  <https://assets-eu.researchsquare.com/files/rs-8735672/v1/1eedf65b756d74a6be07cbf2.docx>

- **CACNA1F-vp and related channel-specific variant predictors** use amino-acid property changes (size, charge, hydrophobicity, position) but not Fourier analysis.
  <https://www.nature.com/articles/s41431-020-0623-y>

- **Ion-channel pathogenicity vs pore hydrophobicity (not variants directly).**
  "Within the subset of residues located at the pore, the hydrophobicity of the pore was the feature most strongly associated with variant pathogenicity."
  Not FFT. Position-restricted.

- **FFT in protein docking (not variants).**
  ZDOCK and related rigid-body docking tools perform a full rotational-translational search using 3D FFT grid correlation. This is spatial, not sequence-based, and does not score variants.
  Referenced in: Var3PPred (2024), PeerJ 2024 autoinflammatory diseases.
  <https://peerj.com/articles/17297/>

- **DNA-level FFT: Tiwari, Ramachandran et al. (1997)** applied FFT to DNA nucleotide sequences for the detection of coding regions via the 3-periodicity peak. GitHub implementations (e.g., `DNA_FT` repositories) reproduce this gene-finder, not a variant classifier.
  Tiwari S. et al., *CABIOS* 13(3):263–270 (1997).
  This is the method sometimes cited as "FFT for DNA" — it identifies coding regions, not variant pathogenicity.

- **Modern state of the art: deep learning.**
  AlphaMissense (Cheng et al., Science 2023) — 200M+ parameters, AUC ~0.915.
  CADD v1.7 (Schubach et al., NAR 2024) — 60+ features, AUC ~0.85.
  PolyPhen-2 (Adzhubei et al.) — AUC ~0.82.
  SIFT (Ng & Henikoff) — AUC ~0.78.
  VariPred, Memo-Patho — protein language model approaches, alignment-free.

### What is novel in this release

This release is the first (to the author's knowledge) to apply a **one-dimensional FFT of the Kyte–Doolittle hydrophobicity signal to score missense variant pathogenicity**, computing the wild-type-to-mutant angular distance between magnitude spectra as the score.

Specifically novel:
1. **Zero training data.** Deterministic analytic method.
2. **Zero databases at runtime.** No MSA, no structure model, no clinical labels.
3. **Zero parameters.** The score is fully determined by the sequence and the variant.
4. **Validated at scale.** 52,555 missense variants, 69 cardiac genes, AUC 0.678, p = 6.92 × 10⁻⁷⁹.
5. **Outperforms the Kyte–Doolittle hydrophobicity-delta baseline** (AUC 0.678 vs 0.621), showing the spectral content captures information beyond scalar property change.
6. **Structural period localisation.** The α-helix harmonic at k = round(N / 3.618) can be inspected separately, identifying which structural frequency a variant disrupts.

## Why past FFT attempts did not reach the variant-pathogenicity endpoint

Reviewing the related work, past FFT-on-protein attempts typically stopped short of variant pathogenicity for three recurring reasons:

1. **Wrong level of comparison.** Early work (Eisenberg 1984, Cornette 1987, Cosic 1994 informational spectrum) compared **spectra of different proteins** to classify them by family or function. They did not compute within-protein, wild-type-to-mutant spectral distance.

2. **DNA-level analyses stayed at nucleotide periodicity.** The Tiwari 1997 method and its GitHub descendants detect the 3-periodicity of coding frames. That signal is in nucleotide space. It cannot discriminate between two amino-acid-level variants of the same coding region.

3. **No scale validation.** Early protein-FFT papers reported on tens of proteins. Clinical variant classification needs thousands of labelled variants spread across many genes. Without that, the signal was dismissed as low-AUC or "conservation-equivalent".

The 52,555-variant validation in this release addresses point 3 directly. Points 1 and 2 are addressed by the method's endpoint: wild-type-to-mutant angular distance on hydrophobicity spectra of the same protein.

## What this release does *not* claim

- **Not better than AlphaMissense on AUC.** 0.678 is moderate. The method is a **complementary evidence type** for ACMG PP3/BP4, not a replacement.
- **Not validated on frameshift or splice variants at scale.** The ALMS1 case is a single retrospective example. The 52,555 cohort is missense only.
- **Not a mechanistic model.** The method quantifies spectral disruption; it does not predict folding, binding, or functional output.

## References

- Cheng J, et al. *Science* 2023;381(6664):eadg7492. AlphaMissense.
- Cornette JL, et al. *J Mol Biol* 1987;195(3):659–685. Hydrophobicity scales and amphipathic structures.
- Cosic I. *IEEE Trans BME* 1994;41(12):1101–1114. Informational spectrum.
- Eisenberg D, et al. *PNAS* 1984;81(1):140–144. The hydrophobic moment.
- Kircher M, et al. *Nat Genet* 2014;46(3):310–315. CADD.
- Kyte J, Doolittle RF. *J Mol Biol* 1982;157(1):105–132. Kyte–Doolittle hydropathy.
- Ng PC, Henikoff S. *Genome Res* 2001;11(5):863–874. SIFT.
- Pintar A, et al. IEEE EMBC 2014. Allergenicity via signal processing.
- Richards S, et al. *Genet Med* 2015;17(5):405–424. ACMG/AMP guidelines.
- Schubach M, et al. *NAR* 2024;52(D1):D1143–D1154. CADD v1.7.
- Tiwari S, Ramachandran S, Bhattacharya A, Bhattacharya S, Ramaswamy R. *CABIOS* 1997;13(3):263–270. FFT for gene prediction.
- Veljkovic V, et al. *IEEE Trans BME* 1985;32(9):672–675. Spectral approach to codon degeneracy.
- Zhou W, et al. *Commun Med* 2025;5:48. Predictor performance across ancestry.

---

© 2026 Interactions Psychology Pty Ltd — compiled from public literature December 2026.
