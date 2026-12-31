# Disclaimer and Legal Scope

**Last updated:** 2026

## About the author and the method

- **Principal research programme:** Trinity Systems / Interactions Psychology Pty Ltd (ACN 656 462 403). This is the research entity that developed the method and is responsible for its release.
- **Author / researcher:** Miguel Cayazaya, psychologist. Miguel Cayazaya is **not a medical doctor, not a cardiologist, not a clinical geneticist**, and this release does not represent any medical specialty. The research is conducted under the author's own research entity, not under a medical practice.
- **AI tools used as coding and writing assistants:** Claude (Anthropic) and others. These tools were used to help implement code, run computations and draft prose under the author's direction. **No AI system designed the method, signed off any result, or provided any clinical interpretation.** The method, the choice of hydrophobicity scale, the statistical protocol and the paper's conclusions originate in the Trinity Systems research programme.
- **Method originally developed:** 2025. **First written up and released:** 2026.

## Intended purpose

This software is a **computational research algorithm**. Its sole intended purpose is to compute a numerical score — the angular distance between two Fourier magnitude spectra — from a protein sequence and a variant description. It outputs a number in degrees. It does not interpret that number, classify variants, diagnose disease, predict clinical outcome, recommend treatment, or inform clinical decisions.

It is produced by **Interactions Psychology Pty Ltd** (ACN 656 462 403), a research entity, as a **research and study output**. The work was done entirely **in silico**, on a computer, using publicly available protein sequences (UniProt) and variant classifications (ClinVar). No human subjects were involved. No clinical trial, laboratory assay, animal model, or prospective investigation was conducted or is proposed. The results in the accompanying paper are **pure computational findings** on a public dataset.

## Not a medical device

This software is **not a medical device** under the Therapeutic Goods Act 1989 (Cth) or under equivalent legislation in any other jurisdiction, because:

1. Its intended purpose, as declared and published by the developer, is **computational research** — not the diagnosis, prevention, monitoring, prediction, prognosis, treatment, or alleviation of any disease, injury, or disability.
2. It is not marketed, promoted, documented, or distributed for clinical use.
3. It outputs a scalar value with no clinical interpretation attached. Any clinical meaning must be supplied externally by a qualified professional operating under their own regulatory framework.
4. It does not integrate with electronic health records, clinical decision support systems, or any patient-facing pathway.

Therapeutic Goods Administration (TGA, Australia) guidance confirms that products not meeting the definition of a medical device are not subject to TGA regulatory requirements. The relevant TGA documents are:
- TGA, *Excluded software-based products*: https://www.tga.gov.au/sites/default/files/2024-07/excluded-software.pdf
- TGA, *Software-based medical devices FAQs*: https://www.tga.gov.au/products/medical-devices/software-and-artificial-intelligence-ai/manufacturing/artificial-intelligence-ai-and-medical-device-software-regulation/software-based-medical-devices-faqs
- TGA report on medical device software including AI, July 2025.

The intended purpose declared here is the governing document for regulatory classification. Any downstream user who redeploys this software for clinical purposes becomes, under TGA guidance and equivalent frameworks (EU MDR, US FDA SaMD), **the manufacturer of a medical device** and assumes all associated regulatory obligations. The original author is not responsible for such downstream use.

## No medical certainty

The scores produced by this software **do not establish medical certainty** of any kind.

- The validation reported in the accompanying paper shows a statistically significant separation between pathogenic and benign missense variants in a retrospective dataset (AUC 0.678, p = 6.92 × 10⁻⁷⁹). This is a population-level statistical signal.
- It does **not** mean an individual variant with a high score is pathogenic.
- It does **not** mean an individual variant with a low score is benign.
- It does **not** predict clinical outcome for any patient.
- It does **not** replace clinical genetic counselling, laboratory functional assays, segregation analysis, or ACMG/AMP variant classification.

## No clinical trial

No clinical trial, interventional study, observational human study, or prospective investigation has been conducted. All results are from retrospective computational analysis of publicly available sequence and classification data. No patient data from any clinical registry has been used to produce the published results.

The Melbourne Children's Heart Transplant Biobank (MCHTB) data referenced in companion documents was **not used** for the validation presented in the public paper. Any analysis of MCHTB data is a separate research protocol under its own ethics and governance.

## Jurisdiction

The author conducts this research in **Australia**, under the Research and Experimental Development framework, through **Interactions Psychology Pty Ltd**, a registered Australian company (ACN 656 462 403).

- The research activity is permitted under Australian law as computational research on publicly available data.
- No prescription, no advice, no diagnosis is issued.
- Publication and open-source release of research tools and papers is a protected activity.

## As-is, no warranty

This software is provided **"AS IS"**, without warranty of any kind, express or implied, including but not limited to the warranties of merchantability, fitness for a particular purpose, and non-infringement. In no event shall the author or Interactions Psychology Pty Ltd be liable for any claim, damages, or other liability, whether in an action of contract, tort, or otherwise, arising from, out of, or in connection with the software or the use or other dealings in the software.

## No liability

Interactions Psychology Pty Ltd and the author:
- Make **no representation** that this software is suitable for any particular use.
- Accept **no liability** for any decision made on the basis of its output.
- Accept **no liability** for any clinical, financial, reputational, or personal harm, direct or indirect, arising from use or misuse of this software.

## Use by clinicians

A qualified clinician, geneticist, or genetic counsellor may **choose** to inspect the output of this software as one of several lines of evidence in their own variant assessment process. That choice, and the clinical responsibility for it, remains entirely with that professional and the regulatory framework they operate under (e.g., RCPA, ACMG/AMP, NATA accreditation). The author provides no clinical advice.

## Use in research

Researchers in any country may use this software freely under the terms of the PolyForm Noncommercial License 1.0.0 (`LICENSE_RESEARCH.txt`). Research publications using this software must cite the accompanying paper.

## Use in commerce

Any commercial use requires a separate commercial licence from Interactions Psychology Pty Ltd. See `LICENSE_COMMERCIAL.md`. Commercial users assume all regulatory responsibility for the jurisdiction and purpose of their deployment.

---

By downloading, using, or incorporating this software, you acknowledge that you have read, understood, and accepted this disclaimer.

**Miguel Cayazaya**
Interactions Psychology Pty Ltd (ACN 656 462 403)
Melbourne, Australia
© 2026 All rights reserved.

