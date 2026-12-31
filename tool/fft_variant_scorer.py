#!/usr/bin/env python3
"""
fft_variant_scorer.py
=====================
FFT harmonic deviation scorer for missense, frameshift, and splice variants.

What this script does:
  1. Convert protein sequence to Kyte-Doolittle hydrophobicity signal.
  2. Compute magnitude spectrum via 1D real FFT.
  3. Compute wildtype and variant spectra.
  4. Report the angular distance between the two normalised spectra,
     in degrees.

The output is a single number. It carries no verdict, no band, no
classification and no clinical interpretation. It is a mathematical
distance between two Fourier spectra. Interpretation, if any, is
the reader's responsibility and must be made outside this software.

Dependencies:   numpy  (optional: requests, if --fetch is used)
No training data. No databases at runtime.

Usage:
  # Missense
  python fft_variant_scorer.py --fasta protein.fasta --position 403 --alt Q

  # Frameshift (truncation)
  python fft_variant_scorer.py --fasta protein.fasta --truncate_at 1559

  # Splice (removes residues from a to b, inclusive)
  python fft_variant_scorer.py --fasta protein.fasta --delete_range 3900 3960

  # Give wild-type and mutant sequence directly
  python fft_variant_scorer.py --wt_seq MKTI... --mut_seq MKTI...

Method originally developed 2025. Software released 2026.
(C) 2026 Miguel Cayazaya
Interactions Psychology Pty Ltd (ACN 656 462 403)
Licensed under PolyForm Noncommercial 1.0.0 for research use.
Commercial use requires a separate licence - see LICENSE_COMMERCIAL.md.

AS IS - NO WARRANTY - NOT A MEDICAL DEVICE - NO CLINICAL CERTAINTY.
See DISCLAIMER.md.
"""
from __future__ import annotations
import argparse
import sys
import numpy as np


# Kyte-Doolittle hydrophobicity scale (J Mol Biol, 1982).
KYTE_DOOLITTLE = {
    'A':  1.8, 'R': -4.5, 'N': -3.5, 'D': -3.5, 'C':  2.5,
    'Q': -3.5, 'E': -3.5, 'G': -0.4, 'H': -3.2, 'I':  4.5,
    'L':  3.8, 'K': -3.9, 'M':  1.9, 'F':  2.8, 'P': -1.6,
    'S': -0.8, 'T': -0.7, 'W': -0.9, 'Y': -1.3, 'V':  4.2,
}


def hydro_signal(seq: str) -> np.ndarray:
    """Protein sequence -> numeric hydrophobicity signal."""
    seq = seq.upper().strip()
    unknown = set(seq) - set(KYTE_DOOLITTLE)
    if unknown:
        # Any non-standard residue (U, O, X, *, stop, gaps) scores 0.
        pass
    return np.array([KYTE_DOOLITTLE.get(aa, 0.0) for aa in seq], dtype=float)


def magnitude_spectrum(signal: np.ndarray) -> np.ndarray:
    """1D real FFT magnitude, L2-normalised."""
    spec = np.abs(np.fft.rfft(signal))
    norm = np.linalg.norm(spec)
    if norm > 0:
        spec = spec / norm
    return spec


def angular_deviation_deg(spec_a: np.ndarray, spec_b: np.ndarray) -> float:
    """Angular distance in degrees between two normalised magnitude spectra.

    If the two spectra differ in length (variant changes sequence length),
    both are truncated to the shorter and renormalised before comparison.
    """
    n = min(len(spec_a), len(spec_b))
    a, b = spec_a[:n], spec_b[:n]
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na > 0: a = a / na
    if nb > 0: b = b / nb
    dot = float(np.clip(np.dot(a, b), -1.0, 1.0))
    return float(np.degrees(np.arccos(dot)))


def score_missense(wt_seq: str, position: int, alt_aa: str) -> float:
    """Score a missense variant. Position is 1-based."""
    if position < 1 or position > len(wt_seq):
        raise ValueError(f"Position {position} outside sequence length {len(wt_seq)}")
    alt_aa = alt_aa.upper()
    if alt_aa not in KYTE_DOOLITTLE:
        raise ValueError(f"Alt residue {alt_aa!r} is not a standard amino acid")
    i = position - 1
    mut_seq = wt_seq[:i] + alt_aa + wt_seq[i+1:]
    return _score(wt_seq, mut_seq)


def score_truncation(wt_seq: str, truncate_at: int) -> float:
    """Score a truncating / frameshift variant.
    truncate_at is the 1-based position of the last remaining residue.
    """
    if truncate_at < 1 or truncate_at > len(wt_seq):
        raise ValueError(f"Truncation at {truncate_at} outside sequence length {len(wt_seq)}")
    mut_seq = wt_seq[:truncate_at]
    return _score(wt_seq, mut_seq)


def score_deletion(wt_seq: str, start: int, end: int) -> float:
    """Score a deletion/splice variant removing residues [start, end] (1-based, inclusive).
    Approximates an exon-skip by removing the protein segment.
    """
    if start < 1 or end > len(wt_seq) or start > end:
        raise ValueError(f"Bad range {start}-{end} for sequence length {len(wt_seq)}")
    mut_seq = wt_seq[:start-1] + wt_seq[end:]
    return _score(wt_seq, mut_seq)


def _score(wt_seq: str, mut_seq: str) -> float:
    return angular_deviation_deg(
        magnitude_spectrum(hydro_signal(wt_seq)),
        magnitude_spectrum(hydro_signal(mut_seq)),
    )


def _load_fasta(path: str) -> str:
    """Read the first protein record in a FASTA file."""
    with open(path, encoding="utf-8") as f:
        lines = [l.strip() for l in f if not l.startswith(">")]
    return "".join(lines).upper()


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.split("\n")[1] if __doc__ else "")
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--fasta", help="Path to FASTA file (first record used)")
    src.add_argument("--wt_seq", help="Wild-type amino-acid sequence")

    var = p.add_mutually_exclusive_group()
    var.add_argument("--position", type=int, help="1-based missense position")
    var.add_argument("--truncate_at", type=int, help="Truncation / frameshift stop position (1-based)")
    var.add_argument("--delete_range", nargs=2, type=int, metavar=("START", "END"),
                     help="Deletion range (1-based, inclusive)")

    p.add_argument("--alt", help="Missense: alternate amino acid (one letter)")
    p.add_argument("--mut_seq", help="Alternative: give full mutant sequence directly")

    a = p.parse_args(argv)

    wt_seq = _load_fasta(a.fasta) if a.fasta else a.wt_seq.upper()

    if a.mut_seq:
        deg = _score(wt_seq, a.mut_seq.upper())
        vtype = "custom"
    elif a.position is not None:
        if not a.alt:
            p.error("--position requires --alt")
        deg = score_missense(wt_seq, a.position, a.alt)
        vtype = f"missense p.{a.position}{a.alt}"
    elif a.truncate_at is not None:
        deg = score_truncation(wt_seq, a.truncate_at)
        vtype = f"truncation at {a.truncate_at}"
    elif a.delete_range is not None:
        s, e = a.delete_range
        deg = score_deletion(wt_seq, s, e)
        vtype = f"deletion {s}-{e}"
    else:
        p.error("Give one of --position+--alt, --truncate_at, --delete_range, or --mut_seq")

    print(f"Wild-type length : {len(wt_seq)}")
    print(f"Variant          : {vtype}")
    print(f"FFT angular dev. : {deg:.4f} deg")
    print()
    print("This number is a mathematical distance between two Fourier spectra.")
    print("It carries no band, no verdict, no classification.")
    print("NOT A DIAGNOSIS. NOT A MEDICAL DEVICE. See DISCLAIMER.md.")


if __name__ == "__main__":
    main()

