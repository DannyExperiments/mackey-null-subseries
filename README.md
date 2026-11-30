# Mackey-null subseries

[![Diagnostics](https://github.com/DannyExperiments/mackey-null-subseries/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/mackey-null-subseries/actions/workflows/diagnostics.yml) [![Partial Lean](https://github.com/DannyExperiments/mackey-null-subseries/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/mackey-null-subseries/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/mackey-null-subseries/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/mackey-null-subseries/actions/workflows/pdf.yml) [![Checksums](https://github.com/DannyExperiments/mackey-null-subseries/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/mackey-null-subseries/actions/workflows/verify.yml) [![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24666154-blue)](https://doi.org/10.5281/zenodo.24666154)

![Four exact all-failure curves in three dimensions](illustration/guide.gif)

Joint manuscript for [Problems 2.3 and 6.6](https://link.springer.com/article/10.1007/s00025-026-02731-3) of Gabriyelyan, Osipov and Reznichenko.

- **Q3944.** A separable complete Hausdorff real topological vector space has a sequence that tends to zero after arbitrary scalar rescaling and for which every infinite subseries diverges. One coordinate of a product of convergence-in-probability spaces is assigned to each candidate subseries. Rare independent events make the terms small in probability while forcing the designated partial sums to diverge.
- **Q3946.** For Tychonoff (X), real (C_k(X)) has (MK) exactly when every sequence of zero sets with compact-finite cozero enlargements has an infinite locally finite subsequence of zero sets. Positive bump tails prove necessity and summable thresholds prove sufficiency. The density-zero ideal gives an explicit countable counterexample.

Read the [paper](paper/main.pdf) or [TeX source](paper/main.tex) and open the [rotatable 3D probability guide](illustration/guide.html) and the [planar proof guide](illustration/index.html) in a browser. The two [original proofs](proofs/) remain byte-for-byte copies. The literature reports cover the source's diagonal product example and Gabriyelyan's earlier zero-set characterization of local completeness. [Q3944 audit](audit/LIT-122.md) · [Q3946 audit](audit/LIT-123.md)

## Reproduce the checks

```sh
python3 audit/check.py
lean formal/Diagonal.lean
shasum -a 256 -c SHA256SUMS.txt
```

The Lean file checks the abstract projection obstruction used in Q3944, given a divergent coordinate witness and a product convergence relation preserved by projection. The measure-theoretic witness, completeness and all of Q3946 are proved analytically in the manuscript. Details of the offline PDF build and the checks are in [build instructions](paper/BUILD.md) and [proof audit](audit/PROOF-AUDIT.md). The packet has internal AI-assisted checking, with priority unestablished and peer review pending. [AI disclosure](AI_DISCLOSURE.md)

[Attribution and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Provenance](PROVENANCE.md) · [Reproducibility](REPRODUCIBILITY.md) · [License status](LICENSE_STATUS.md)
