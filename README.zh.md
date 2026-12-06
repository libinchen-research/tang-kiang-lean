# tang-kiang-lean

[![Lean build](https://github.com/libinchen-research/tang-kiang-lean/actions/workflows/build.yml/badge.svg)](https://github.com/libinchen-research/tang-kiang-lean/actions/workflows/build.yml)

[English](README.md)

本仓库用 **Lean 4 / Mathlib** 对**唐敖庆、江元生**的分子轨道图形理论做了机器验证，并把它应用到唐敖庆 1975 年的电环化反应理论上。

- 所有定理都没有 `sorry`，只依赖 Lean 的三个标准公理：`propext`、`Classical.choice`、`Quot.sound`。
- 定理陈述直接取自**中文原始论文**，并注明了页码。
- 所有结果对交换环上任意加权对称矩阵成立，因此也包括杂原子参数 δ 和 η。
- 不声称新数学。贡献在于对照原文的精确转写和完整的机器验证。

## 原始文献

1. 唐敖庆、江元生，《分子轨道的图形理论》，中国科学 1976 年第 1 期，49–64 页。
2. 唐敖庆，《分子轨道对称守恒原理的新发展》，中国科学 1975 年第 2 期，213 页起。

## 已形式化的内容

| 原文结果 | Lean 定理 | 文件 |
|---|---|---|
| 定理 1：割断不在环上的键（1976，第 51 页；含杂键 −η²，第 61 页） | `charpoly_bridge`、`charpoly_bridge_symm` | `Theorem1.lean` |
| (4) 式：多烯烃本征多项式 g_n | `charpoly_pathMat` | `Polyene.lean` |
| (6) 式：g_{l+m} = g_l g_m − g_{l−1} g_{m−1} | `g_add` | `Polyene.lean` |
| (7) 式：g_n(2cos θ)·sin θ = sin((n+1)θ) | `g_eval_two_cos` | `PolyeneLevels.lean` |
| (8) 式：g_n = ∏ (x − 2cos(pπ/(n+1))) | `g_eq_prod` | `PolyeneLevels.lean` |
| 定理 2：环上的键，每个单环贡献 −2（1976，第 54 页；含杂环 −2η²，第 62 页） | `charpoly_bond`、`charpoly_bond_symm` | `Theorem2.lean` |
| 定理 3 第 1 款：对称面只割断键（1976，第 57 页） | `charpoly_mirror` | `Theorem3.lean` |
| 唐敖庆 1975 (5) 式：电环化体系的本征多项式 | `charpoly_cycMat`、`tang1975_eq5` | `Electrocyclic.lean` |

未形式化的部分：定理 3 第 2、3 款。原文没有说明这两种情况下键权怎么处理，详见论文。


### 高分子反应统计理论

| 原文结果 | Lean 定理 | 文件 |
|---|---|---|
| 1956 (6) 式是方程组 (1) 的解（水浓度任意） | `flory_solves` | `Polycondensation.lean` |
| 1956 (3)(4) 式 | `flory_total`、`flory_extent` | `Polycondensation.lean` |
| 1956 (11)–(13) 式：平均分子量及平衡比值 | `Mn_eq`、`Mw_eq`、`Mz_eq`、`equilibrium_ratios` | `Polycondensation.lean` |
| 1956 (8)(10)(18)(22) 式：AB 型封闭解 | `sol8`、`sol10`、`sol18`、`sol22` | `Polycondensation.lean` |
| 1956 (30)(32)(35) 式：AA+BB 型封闭解 | `sol30`、`eq32`、`sol35` | `Polycondensation.lean` |
| 1989-I (9)–(11)、(14)–(16)、(21)、(20)、(22)、(23)–(25) 式 | `eq9_10_11`、`eq14_16`、`eq21`、`eq20`、`eq22`、`eq23`、`eq24`、`eq25` | `Curing1989.lean` |
| 1989-II (13)⇒(44)(45)，(46) 式中 H 的来历，(40)–(42)、(51)、(53) 式 | `recursion_closure`、`H_eq`、`eq40`、`eq41`、`eq51`、`eq53` | `Curing1989.lean` |
| 1989-III (21)(42) 式、Γ 函数步骤、渐近分布与矩公式一致、标度律 (69)(70) | `AK_closed`、`Gamma_nat_add_half`、`moment_asymptotic`、`n_xi`、`scaling_laws` | `Curing1989Scaling.lean` |

| 加聚：活性链分布 (21)(22) 满足 (15)(16)；泊松分布 (30)；逐步引发 (34) | `eq15`、`eq16`、`eq30`、`eq34` | `Polyaddition.lean` |
| 凝胶化条件与凝胶化范围 (1)–(10)；溶胶–凝胶分配 (39)–(50) | `gel_range`、`eq39`、`eq42`、`eq43`、`eq48_50` | `Polyaddition.lean` |

加聚部分依据汤心颐 2005 与杨梅林–沈家骢 1989 两篇综述（二手文献）。形式化中发现的问题见英文 README。

## 复现

需要先安装 [elan](https://github.com/leanprover/elan)。

```bash
lake exe cache get      # 下载预编译的 Mathlib
lake build
lake env lean TangKiang/Audit.lean   # 打印每条主定理依赖的公理
```

工具链版本：Lean 4.15.0，Mathlib `v4.15.0`。

## 论文

`papers/` 文件夹里有两篇论文的 LaTeX 源文件和 PDF。

## 数值核对

`scripts/` 里的 SymPy 脚本把原文公式和直接展开的行列式逐一比对。这些核对独立于 Lean 证明。

## AI 工具使用说明

Lean 证明、数值核对和论文初稿是在 Claude（Anthropic）的辅助下完成的。作者主导整个工作，对照原文扫描件核对了转写，并对内容负责。所有形式化结论都经过 Lean 内核检查。

## 许可证

Apache-2.0。
