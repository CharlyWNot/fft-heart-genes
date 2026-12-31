#!/usr/bin/env python3
"""
alms1_example.py
=================
Worked example: score two ALMS1 variants reported as VUS in 2019 and
reclassified Pathogenic in 2026.

Variant 1:  NM_015120.4(ALMS1):c.4642dup
            p.Arg1550LysfsTer10
            Frameshift, premature stop at residue 1559
            (62.6% of the 4,168-aa protein lost).

Variant 2:  NM_015120.4(ALMS1):c.12296-2A>G
            Splice acceptor variant, predicted exon 21 skip
            (~61 residues removed, 1.5% of protein).

Reference sequence: UniProt Q8TCU4 (ALMS1, 4,168 aa, canonical).

Expected output (numbers only, no interpretation):
    Variant 1 (truncation):  ~43 deg
    Variant 2 (deletion):    ~37 deg

Public record of the two variants: both were classified Variants
of Uncertain Significance in 2019 and reclassified Pathogenic in
2026 by the reporting laboratories. That is a public clinical fact,
not an output of this software.

This is a single retrospective case, not a scale validation of
frameshift or splice scoring.

Dependencies: numpy, urllib (standard library).
Fetches the ALMS1 sequence from UniProt REST (one HTTP GET).
"""
from __future__ import annotations
import sys
import os
import urllib.request

# Allow running this script from inside examples/ or from the repo root.
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tool"))

from fft_variant_scorer import (
    score_truncation,
    score_deletion,
)


def fetch_uniprot_fasta(accession: str = "Q8TCU4") -> str:
    url = f"https://rest.uniprot.org/uniprotkb/{accession}.fasta"
    req = urllib.request.Request(url, headers={"User-Agent": "fft-scorer/1.0"})
    with urllib.request.urlopen(req) as r:
        text = r.read().decode("utf-8")
    seq = "".join(l.strip() for l in text.splitlines() if not l.startswith(">"))
    return seq.upper()


def main() -> None:
    print("=" * 60)
    print("ALMS1 compound heterozygote - retrospective FFT scoring")
    print("Interactions Psychology Pty Ltd - Research output")
    print("=" * 60)

    seq = fetch_uniprot_fasta("Q8TCU4")
    print(f"\nFetched Q8TCU4: {len(seq)} residues\n")

    # Variant 1: frameshift, truncation at residue 1559.
    d1 = score_truncation(seq, truncate_at=1559)
    lost1 = (len(seq) - 1559) / len(seq) * 100.0
    print(f"Variant 1  p.Arg1550LysfsTer10 (truncation at 1559)")
    print(f"   Residues lost : {len(seq) - 1559}  ({lost1:.1f}% of protein)")
    print(f"   FFT angular dev : {d1:.4f} deg\n")

    # Variant 2: splice acceptor -> exon 21 skipped, ~61 residues.
    # Approximate boundaries (exon 21 in Q8TCU4 ~ residues 3900-3960).
    d2 = score_deletion(seq, start=3900, end=3960)
    lost2 = 61 / len(seq) * 100.0
    print(f"Variant 2  c.12296-2A>G (exon 21 skip, residues 3900-3960)")
    print(f"   Residues lost : 61  ({lost2:.1f}% of protein)")
    print(f"   FFT angular dev : {d2:.4f} deg\n")

    print("-" * 60)
    print("These numbers are mathematical distances between Fourier spectra.")
    print("They carry no band, no verdict, no classification.")
    print("NOT A DIAGNOSIS. NOT A MEDICAL DEVICE. See DISCLAIMER.md.")


if __name__ == "__main__":
    main()
