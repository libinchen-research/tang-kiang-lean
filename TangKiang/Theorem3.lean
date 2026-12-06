import TangKiang.Theorem1

/-!
# 唐敖庆—江元生 定理 3 第 1 款（对称面只割断键、不通过原子）

原文：中国科学 1976(1)，第 57 页。
原文转述：对称面只割断键而不通过原子时，只需考虑等分后的半图形 G₁；再把割断的键连同端点原子抽去，
得 G₂、G₃ 等；抽去一根键的贡献，对称为 −1，反对称为 +1；本征多项式 = 对称因子 × 反对称因子。

## 建模
* 原子集 = 两个镜像半边 `H ⊕ H`，镜面反射交换两半。
* 半边内部的矩阵为 `B`；被割断的键组成 `Cb`（`Cb i j` = 半边 1 的原子 i 与半边 2 中 j 的镜像之间的键权）。
  镜面对称 ⇔ 整个矩阵为 `fromBlocks B Cb Cb B`。
* 对称因子 = `(B + Cb).charpoly`，反对称因子 = `(B - Cb).charpoly`。
  当每根割断键连接一对镜像原子（`Cb` 为对角，原文所有算例都是这种情况）时，
  `B ± Cb` 就是在半图形上该原子处加 ±1 的自环；按定理 1 的方式展开该自环，
  "抽去"的贡献对称时为 −1、反对称时为 +1，这正是原文的图形规则。
* 定理 3 第 2、3 款（对称面通过原子）原文对键权的处理没有明确写出（例如奇多烯烃
  P^(S) = g_{(n+1)/2} − g_{(n−3)/2} 隐含键权 √2），此处不形式化。
-/

open Matrix Polynomial

namespace TangKiang

variable {H : Type*} [Fintype H] [DecidableEq H] {S : Type*} [CommRing S]

/-- 分块恒等式：det [[P, Q], [Q, P]] = det(P + Q) · det(P − Q)。 -/
theorem det_fromBlocks_symm (P Q : Matrix H H S) :
    (fromBlocks P Q Q P).det = (P + Q).det * (P - Q).det := by
  have hL : (fromBlocks (1 : Matrix H H S) (1 : Matrix H H S) (0 : Matrix H H S) (1 : Matrix H H S)).det = 1 := by
    rw [det_fromBlocks_zero₂₁, det_one, one_mul]
  have hR : (fromBlocks (1 : Matrix H H S) (-1 : Matrix H H S) (0 : Matrix H H S) (1 : Matrix H H S)).det = 1 := by
    rw [det_fromBlocks_zero₂₁, det_one, one_mul]
  have hprod : fromBlocks (1 : Matrix H H S) (1 : Matrix H H S) (0 : Matrix H H S) (1 : Matrix H H S) *
      fromBlocks P Q Q P *
      fromBlocks (1 : Matrix H H S) (-1 : Matrix H H S) (0 : Matrix H H S) (1 : Matrix H H S) = fromBlocks (P + Q) 0 Q (P - Q) := by
    simp only [fromBlocks_multiply, one_mul, zero_mul, add_zero, zero_add, mul_one, mul_neg,
      neg_mul, mul_zero]
    abel_nf
  have := congrArg det hprod
  rw [det_mul, det_mul, hL, hR, one_mul, mul_one, det_fromBlocks_zero₁₂] at this
  exact this

variable {R : Type*} [CommRing R]

theorem charmatrix_fromBlocks_symm (B Cb : Matrix H H R) :
    charmatrix (fromBlocks B Cb Cb B) =
      fromBlocks (charmatrix B) (-Cb.map C) (-Cb.map C) (charmatrix B) := by
  ext (i | i) (j | j) <;>
    simp [charmatrix_apply, diagonal_apply, fromBlocks]

theorem charmatrix_add (B Cb : Matrix H H R) :
    charmatrix (B + Cb) = charmatrix B + (-Cb.map C) := by
  ext i j
  simp [charmatrix_apply, sub_add_eq_sub_sub, sub_eq_add_neg]
  try ring

theorem charmatrix_sub (B Cb : Matrix H H R) :
    charmatrix (B - Cb) = charmatrix B - (-Cb.map C) := by
  ext i j
  simp [charmatrix_apply, sub_eq_add_neg]
  try ring

/-- **定理 3 第 1 款（矩阵形式）**：镜面只割断键时，
本征多项式 = 对称因子 `(B + Cb).charpoly` × 反对称因子 `(B − Cb).charpoly`。 -/
theorem charpoly_mirror (B Cb : Matrix H H R) :
    (fromBlocks B Cb Cb B).charpoly = (B + Cb).charpoly * (B - Cb).charpoly := by
  rw [Matrix.charpoly, Matrix.charpoly, Matrix.charpoly, charmatrix_fromBlocks_symm,
    det_fromBlocks_symm, charmatrix_add, charmatrix_sub]

end TangKiang
