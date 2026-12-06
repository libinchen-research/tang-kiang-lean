# tang-kiang-lean

[![Lean build](https://github.com/libinchen-research/tang-kiang-lean/actions/workflows/build.yml/badge.svg)](https://github.com/libinchen-research/tang-kiang-lean/actions/workflows/build.yml)

[中文说明](README.zh.md)

Machine-checked formalization, in **Lean 4 / Mathlib**, of the graph theory of molecular orbitals of
**Tang Au-chin (唐敖庆) and Kiang Yuan-sun (江元生)**, together with an application to Tang's 1975 theory of
electrocyclic reactions.

- Every theorem is **sorry-free**. It depends only on Lean's standard axioms `propext`, `Classical.choice` and `Quot.sound`.
- Statements are transcribed from the **original Chinese papers**, with page references.
- All results hold for arbitrary weighted symmetric matrices over a commutative ring. This covers heteroatom parameters δ and η.
- No new mathematics is claimed. The contribution is the faithful transcription and the complete machine-checked proofs.

## Sources

1. 唐敖庆、江元生，《分子轨道的图形理论》，中国科学 1976 年第 1 期，49–64 页.
   Tang Au-chin, Kiang Yuan-sun, *Graph theory of molecular orbitals*, Scientia Sinica (Chinese ed.) 1976(1):49–64.
2. 唐敖庆，《分子轨道对称守恒原理的新发展》，中国科学 1975 年第 2 期，213 页起.
   Tang Au-chin, *New developments of the principle of conservation of molecular orbital symmetry*, Scientia Sinica (Chinese ed.) 1975(2):213ff.

## What is formalized

| Source result | Lean theorem | File |
|---|---|---|
| Theorem 1: cutting a bond on no ring (1976, p. 51; heteroatom −η², p. 61) | `charpoly_bridge`, `charpoly_bridge_symm` | `Theorem1.lean` |
| Eq. (4): polyene polynomial g_n | `charpoly_pathMat` | `Polyene.lean` |
| Eq. (6): g_{l+m} = g_l g_m − g_{l−1} g_{m−1} | `g_add` | `Polyene.lean` |
| Eq. (7): g_n(2cos θ)·sin θ = sin((n+1)θ) | `g_eval_two_cos` | `PolyeneLevels.lean` |
| Eq. (8): g_n = ∏ (x − 2cos(pπ/(n+1))) | `g_eq_prod` | `PolyeneLevels.lean` |
| Theorem 2: ring bond, −2 per ring (1976, p. 54; −2η², p. 62) | `charpoly_bond`, `charpoly_bond_symm` | `Theorem2.lean` |
| Theorem 3, case 1: mirror plane cutting bonds only (1976, p. 57) | `charpoly_mirror` | `Theorem3.lean` |
| Tang 1975, eq. (5): electrocyclic secular polynomial | `charpoly_cycMat`, `tang1975_eq5` | `Electrocyclic.lean` |

Not formalized: Theorem 3, cases 2–3. There the source leaves the treatment of bond weights implicit; see the paper.

## Reproduce

Requires [elan](https://github.com/leanprover/elan).

```bash
lake exe cache get      # download prebuilt Mathlib
lake build
lake env lean TangKiang/Audit.lean   # prints the axioms used by each main theorem
```

Toolchain: Lean 4.15.0, Mathlib `v4.15.0`.

## Papers

The `papers/` folder contains the LaTeX sources and PDFs:

- *A Machine-Checked Formalization of the Tang–Kiang Graph Theory of Molecular Orbitals in Lean 4*
- *A Machine-Checked Derivation of Tang's Electrocyclic Secular Polynomial (1975) from Graphical Rules*

## Numerical cross-checks

The scripts in `scripts/` use SymPy to check the transcription against directly expanded determinants:

- `examples_check.py`: equations of the 1976 paper.
- `thm2_check.py`: Theorem 2 on 40 random weighted graphs.
- `eq1975_5.py`: equation (5) of the 1975 paper.

These checks are independent of the Lean proofs.

## Use of AI tools

The Lean proofs, the numerical checks and the first drafts of the papers were produced with the assistance of
Claude (Anthropic). The author directed the work, checked the transcriptions against the original scans, and is
responsible for the content. All formal claims are checked by the Lean kernel.

## Citation

See `CITATION.cff`, or use the "Cite this repository" button on GitHub.

## License

Apache-2.0.
