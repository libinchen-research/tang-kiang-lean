# tang-kiang-lean

[![Lean build](https://github.com/libinchen-research/tang-kiang-lean/actions/workflows/build.yml/badge.svg)](https://github.com/libinchen-research/tang-kiang-lean/actions/workflows/build.yml)

[中文说明](README.zh.md)

Machine-checked formalization, in **Lean 4 / Mathlib**, of results of **Tang Au-chin (唐敖庆)** and co-workers:
the Tang–Kiang graph theory of molecular orbitals, Tang's 1975 theory of electrocyclic reactions,
the Tang–Kiang kinetics of polycondensation–cleavage (1956), and the curing theory of general A_aB_b
polycondensation (1989), and Tang's statistical theory of addition polymerization, gelation range and sol–gel
partition as presented in two review articles.

- Every theorem is **sorry-free**. It depends only on Lean's standard axioms `propext`, `Classical.choice` and `Quot.sound`.
- Statements are transcribed from the **original Chinese papers**, with page references.
- The graph-theory results hold for arbitrary weighted symmetric matrices over a commutative ring. This covers heteroatom parameters δ and η.
- No new mathematics is claimed. The contribution is the faithful transcription and the complete machine-checked proofs.

## Sources

1. 唐敖庆、江元生，《分子轨道的图形理论》，中国科学 1976 年第 1 期，49–64 页.
   Tang Au-chin, Kiang Yuan-sun, *Graph theory of molecular orbitals*, Scientia Sinica (Chinese ed.) 1976(1):49–64.
2. 唐敖庆，《分子轨道对称守恒原理的新发展》，中国科学 1975 年第 2 期，213 页起.
   Tang Au-chin, *New developments of the principle of conservation of molecular orbital symmetry*, Scientia Sinica (Chinese ed.) 1975(2):213ff.
3. 唐敖庆、江元生，《缩聚-裂解反應動力学的理论分析》，化学学报 1956, 22(4): 271–286.
4. 唐敖庆、李泽生、孙家钟、汤心颐，《一般的 A_aB_b 缩聚反应的固化理论》I. 溶胶分数和凝胶化条件；II. 高分子矩问题；III. 标度研究，
   中国科学 B 辑 1989 年第 5 期，449–452、453–459、460–466 页.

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

### Polymer reaction statistics (sources 3 and 4)

| Source result | Lean theorem | File |
|---|---|---|
| 1956 eq. (6) solves the infinite kinetic system (1) for any water concentration w(t) | `flory_solves` | `Polycondensation.lean` |
| 1956 eqs. (3)(4): unit conservation; p is the extent of reaction | `flory_total`, `flory_extent` | `Polycondensation.lean` |
| 1956 eqs. (11)–(13): Mn, Mw, Mz and the equilibrium ratios | `Mn_eq`, `Mw_eq`, `Mz_eq`, `equilibrium_ratios` | `Polycondensation.lean` |
| 1956 eqs. (8)(9), (10), (18)(19), (22): closed-form p(t), AB type | `sol8`, `sol10`, `sol18`, `sol22` | `Polycondensation.lean` |
| 1956 eqs. (29)–(32), (35)–(37): closed-form p(t), AA+BB type | `sol30`, `eq32`, `sol35`, `sol35_init` | `Polycondensation.lean` |
| 1989-I eqs. (9)–(11), (14)–(16) | `eq9_10_11`, `eq14_16` | `Curing1989.lean` |
| 1989-I eq. (21) from (17)(18) | `eq21`, `eq17_18_imp_21` | `Curing1989.lean` |
| 1989-I eqs. (20), (22): derivatives along the sol branch at X = Y = 1 | `eq20`, `eq22` | `Curing1989.lean` |
| 1989-I eq. (23): gel condition; special cases (24), (25) | `eq23`, `eq24`, `eq25` | `Curing1989.lean` |
| 1989-II: recursion (13) ⇒ (44)(45); identity behind H in (46) | `recursion_closure`, `H_eq` | `Curing1989.lean` |
| 1989-II eqs. (40)–(42), (51), (53) | `eq40`, `eq41`, `eq51`, `eq53` | `Curing1989.lean` |
| 1989-III eq. (21): A_K = (2K−5)!! H^{K−2} E | `AK_closed` | `Curing1989Scaling.lean` |
| 1989-III Γ-function steps of (51)–(55) | `Gamma_nat_add_half`, `Gamma_neg_half` | `Curing1989Scaling.lean` |
| 1989-III: asymptotic distribution (44) with B from (40) reproduces the moments (22) | `moment_asymptotic`, `lambda_indep` | `Curing1989Scaling.lean` |
| 1989-III eq. (42) (σ = 1/2) and scaling laws (69)(70) | `n_xi`, `scaling_laws` | `Curing1989Scaling.lean` |
| Addition polymerization: active-chain distribution (21)(22) solves (15)(16) (review [T05]; Tang 1962 via [YS89]) | `eq15`, `eq16`, `Fsum_eq` | `Polyaddition.lean` |
| Instantaneous initiation, Poisson distribution (30); stepwise initiation (34) | `eq30`, `eq34` | `Polyaddition.lean` |
| Gelation condition (1)–(5) and gelation range (6)–(10) | `eq3`, `eq4`, `eq5`, `gel_range` | `Polyaddition.lean` |
| Sol–gel partition (39)–(43); A₂–B₃ case (48)–(50) | `eq39`, `eq42`, `eq40`, `eq43`, `w_eq`, `eq48_50` | `Polyaddition.lean` |

[T05] 汤心颐, 统计理论在高分子反应中的应用, 高分子通报 2005(4): 42–50. [YS89] 杨梅林、沈家骢, 加聚反应微观动力学, 高分子通报 1989(2). These are secondary sources; Tang's original papers on addition polymerization were not available.

Notes found during formalization:

- 1956 eq. (14) prints “+2” where “+b” is required.
- 1956, AA+BB equilibrium: the ratio [P_2n]/[P″_2n−1] printed in the paper is half of the value derived from eq. (27) (SymPy, `scripts/poly1956_sec2b.py`); possibly a typo or a different convention.
- 1989-I: passing from (20)(22) to (23) needs P_aa + P_ab ≠ P_bb + P_ba. When the two sums are equal, (22) gives Y′ = 1 and (20) becomes an identity, so the argument does not determine the gel condition.
- 1989-I eq. (15) prints X^{2a−1}X^{2b−1}; it should be X^{2a−1}Y^{2b−1}.
- 1989-II: recursion (13) itself rests on distribution-function sums with unspecified combinatorial factors and is taken as a hypothesis. Only the steps after (13) are formalized.
- [T05] (5) prints (2r_A)^{1/2}; it should be (2r_A)^{−1/2}. (18)–(21) print α(t)−α(t) for α(t)−α(τ). (14) and (23) disagree on the summation range (j>i vs j<i). (45) prints the exponent b; it should be b−1.
- Not formalized: 1956 Section 2 distribution (27) ⇒ (23) (SymPy-checked for n = 1..4 only), 1956 Section 3; 1989-III eqs. (19), (25)(26), (58)–(64).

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
- *Machine-Checked Verification of Tang Au-chin's Statistical Theory of Polymer Reactions in Lean 4* (`tang_polymer_lean`)
- *Machine-Checked Verification in Lean 4 of Tang Au-chin's Statistical Theory of Addition Polymerization, Gelation Range and Sol–Gel Partition* (`tang_polyaddition_lean`)

## Numerical cross-checks

The scripts in `scripts/` use SymPy to check the transcription against directly expanded determinants:

- `examples_check.py`: equations of the 1976 paper.
- `thm2_check.py`: Theorem 2 on 40 random weighted graphs.
- `eq1975_5.py`: equation (5) of the 1975 paper.
- `poly1956_check.py`, `poly1956_sec2.py`, `poly1956_sec2b.py`: the 1956 kinetics paper.
- `poly1956_certificates.py`, `curing1989_certificates.py`: coefficients used in `linear_combination` steps.
- `curing1989_check.py`: the 1989 curing-theory papers.

These checks are independent of the Lean proofs.

## Use of AI tools

The Lean proofs, the numerical checks and the first drafts of the papers were produced with the assistance of
Claude (Anthropic). The author directed the work, checked the transcriptions against the original scans, and is
responsible for the content. All formal claims are checked by the Lean kernel.

## Citation

See `CITATION.cff`, or use the "Cite this repository" button on GitHub.

## License

Apache-2.0.
