import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.Data.Nat.Factorial.DoubleFactorial

/-!
# 唐敖庆等 1989：一般的 A_aB_b 缩聚反应的固化理论 III. 标度研究

原文：中国科学 B 辑 1989 年第 5 期，第 460–466 页。

这里形式化的是原文中可以严格陈述的数学步骤：
* (21) 式：A₂ = E，A_K = (2K−5)·H·A_{K−1}（循环公式在 D = D⁰ 处）⇒ A_K = (2K−5)!! H^{K−2} E。
* (51)–(55) 式所用的 Γ 函数性质：Γ(K − 3/2)/Γ(1/2) = (2K−5)!!/2^{K−2}（K ≥ 2），
  Γ(−1/2) = −2 Γ(1/2)。
* (44)(46)(47)(40) 式的一致性：取渐近分布 P̃ₙ = B n^{−5/2} e^{−λn}，B = E/√(2πH)，
  λ = (K′ − 3/2)/n_ξ(K′) = |D−D⁰|²/(2H)（与 K′ 无关），则对每个 K ≥ 2
  ∫₀^∞ n^K P̃ₙ dn = A_K |D − D⁰|^{−(2K−3)}，正好是 (22) 式。
* (42) 式：n_ξ(K) = M_{K+1}/M_K = (2K−3) H |D−D⁰|^{−2}，即 σ = 1/2。
* (69)(70) 式：σ = 1/2, τ = 5/2, β = 1, γ_K = 2K−3 满足广义标度律。

未形式化：(19) 与 (25)(26) 式（需要在 D = D⁰ 处对 ∂S/∂P 取极限，原文未给出足够细节），
(31)–(39) 的推导过程（原文是启发式的，这里只验证其结论 (44) 与矩公式一致），
(58)–(64) 式中对 M₁ 符号与常数 μ 的处理。
-/

open Real MeasureTheory Set
open scoped Nat

namespace Curing1989III

/-- (2k−1)!!，k = 0 时为 1。对应原文的 (2K−5)!!，K = k + 2。 -/
def df (k : ℕ) : ℝ := ((2 * k - 1)‼ : ℕ)

theorem df_zero : df 0 = 1 := by simp [df]

theorem df_succ (k : ℕ) : df (k + 1) = (2 * k + 1) * df k := by
  unfold df
  rcases k with _ | k
  · simp
  · have : 2 * (k + 1 + 1) - 1 = (2 * k + 1) + 2 := by omega
    rw [this, Nat.doubleFactorial_add_two]
    have h2 : 2 * (k + 1) - 1 = 2 * k + 1 := by omega
    rw [h2]
    push_cast
    ring

/-- **(21) 式**：A₂ = E 且 A_{K+1} = (2K−3) H A_K（K ≥ 2）⇒ A_{k+2} = (2k−1)!! H^k E。 -/
theorem AK_closed (E H : ℝ) (A : ℕ → ℝ) (h2 : A 2 = E)
    (hrec : ∀ K, 2 ≤ K → A (K + 1) = (2 * (K : ℝ) - 3) * H * A K) :
    ∀ k : ℕ, A (k + 2) = df k * H ^ k * E := by
  intro k
  induction k with
  | zero => simp [h2, df_zero]
  | succ k ih =>
    rw [show k + 1 + 2 = (k + 2) + 1 by ring, hrec (k + 2) (by omega), ih, df_succ]
    push_cast
    ring

/-- Γ(k + 1/2) = (2k−1)!!/2^k · √π。等价于原文 Γ(K−3/2)/Γ(1/2) = (2K−5)!!/2^{K−2}。 -/
theorem Gamma_nat_add_half (k : ℕ) : Gamma (k + 1 / 2) = df k / 2 ^ k * √π := by
  induction k with
  | zero =>
    simp only [Nat.cast_zero, zero_add, df_zero, pow_zero, div_one, one_mul]
    exact Gamma_one_half_eq
  | succ k ih =>
    have hs : (k : ℝ) + 1 / 2 ≠ 0 := by positivity
    rw [show ((k + 1 : ℕ) : ℝ) + 1 / 2 = ((k : ℝ) + 1 / 2) + 1 by push_cast; ring,
      Gamma_add_one hs, ih, df_succ]
    field_simp
    ring

/-- (52)(55) 式所用：Γ(1/2) = (−1/2) Γ(−1/2)，即 Γ(−1/2) = −2√π。 -/
theorem Gamma_neg_half : Gamma (-1 / 2) = -2 * √π := by
  have h := Gamma_add_one (s := -1 / 2) (by norm_num)
  rw [show (-1 / 2 : ℝ) + 1 = 1 / 2 by norm_num, Gamma_one_half_eq] at h
  linarith

/-- (47) 式的 λ 与 K′ 无关：n_ξ(K′) = (2K′−3) H δ^{−2} ⇒ (K′ − 3/2)/n_ξ(K′) = δ²/(2H)。 -/
theorem lambda_indep (K' : ℕ) (hK : 2 ≤ K') (H δ : ℝ) (hH : 0 < H) (hδ : δ ≠ 0) :
    ((K' : ℝ) - 3 / 2) / ((2 * K' - 3) * H / δ ^ 2) = δ ^ 2 / (2 * H) := by
  have hK' : (2 * (K' : ℝ) - 3) ≠ 0 := by
    have : (2 : ℝ) ≤ K' := by exact_mod_cast hK
    linarith
  field_simp
  ring

/-- **(42) 式**：M_K = A_K/δ^{2K−3} 时 n_ξ(K) = M_{K+1}/M_K = (2K−3) H/δ²（σ = 1/2）。 -/
theorem n_xi (k : ℕ) (E H δ : ℝ) (hE : E ≠ 0) (hH : H ≠ 0) (hδ : δ ≠ 0) :
    (df (k + 1) * H ^ (k + 1) * E / δ ^ (2 * (k + 1) + 1)) /
      (df k * H ^ k * E / δ ^ (2 * k + 1)) = (2 * ((k + 2 : ℕ) : ℝ) - 3) * H / δ ^ 2 := by
  have hdf : df k ≠ 0 := by
    unfold df; exact_mod_cast (Nat.doubleFactorial_pos _).ne'
  rw [df_succ]
  push_cast
  field_simp
  ring

/-- **渐近分布与 K 次矩的一致性**（(44)(46)(40)(21)(22) 式）。K = k + 2 ≥ 2，δ = |D − D⁰| > 0，
H > 0。取 B = E/√(2πH)、λ = δ²/(2H)，则
∫₀^∞ n^K · B n^{−5/2} e^{−λn} dn = (2K−5)!! H^{K−2} E / δ^{2K−3}。 -/
theorem moment_asymptotic (k : ℕ) (E H δ : ℝ) (hH : 0 < H) (hδ : 0 < δ) :
    ∫ n in Ioi (0 : ℝ), n ^ ((k + 2 : ℕ) : ℝ) *
        (E / √(2 * π * H) * n ^ (-(5 / 2 : ℝ)) * exp (-(δ ^ 2 / (2 * H) * n))) =
      df k * H ^ k * E / δ ^ (2 * k + 1) := by
  set lam := δ ^ 2 / (2 * H) with hlam
  have hl : 0 < lam := by positivity
  have hcongr : ∀ n ∈ Ioi (0 : ℝ), n ^ ((k + 2 : ℕ) : ℝ) *
      (E / √(2 * π * H) * n ^ (-(5 / 2 : ℝ)) * exp (-(lam * n))) =
      E / √(2 * π * H) * (n ^ (((k : ℝ) + 1 / 2) - 1) * exp (-(lam * n))) := by
    intro n hn
    have hn' : 0 < n := hn
    have : n ^ ((k + 2 : ℕ) : ℝ) * n ^ (-(5 / 2 : ℝ)) = n ^ (((k : ℝ) + 1 / 2) - 1) := by
      rw [← rpow_add hn']
      congr 1
      push_cast
      ring
    calc n ^ ((k + 2 : ℕ) : ℝ) * (E / √(2 * π * H) * n ^ (-(5 / 2 : ℝ)) * exp (-(lam * n)))
        = E / √(2 * π * H) * ((n ^ ((k + 2 : ℕ) : ℝ) * n ^ (-(5 / 2 : ℝ))) * exp (-(lam * n))) := by
          ring
      _ = _ := by rw [this]
  rw [setIntegral_congr_fun measurableSet_Ioi hcongr, integral_mul_left,
    integral_rpow_mul_exp_neg_mul_Ioi (by positivity) hl, Gamma_nat_add_half]
  -- (1/λ)^(k+1/2) = (1/λ)^k · √(1/λ)
  have hpow : (1 / lam) ^ ((k : ℝ) + 1 / 2) = (1 / lam) ^ k * √(1 / lam) := by
    rw [rpow_add (by positivity), rpow_natCast, sqrt_eq_rpow]
  rw [hpow]
  have h1 : √(1 / lam) = √(2 * H) / δ := by
    rw [hlam, one_div_div, sqrt_div' _ (by positivity : (0:ℝ) ≤ δ ^ 2), sqrt_sq hδ.le]
  have h2 : √(2 * π * H) = √2 * √π * √H := by
    rw [sqrt_mul' _ hH.le, sqrt_mul' _ pi_pos.le]
  have h3 : √(2 * H) = √2 * √H := sqrt_mul' _ hH.le
  rw [h1, h2, h3, hlam]
  have hs2 : 0 < √2 := by positivity
  have hsp : 0 < √π := sqrt_pos.mpr pi_pos
  have hsH : 0 < √H := sqrt_pos.mpr hH
  field_simp
  ring

/-- **(69)(70) 式**：σ = 1/2, τ = 5/2, β = 1, γ_K = 2K − 3 满足 τ − 2 = σβ 与 K + 1 − τ = σγ_K。 -/
theorem scaling_laws (K : ℝ) :
    let σ : ℝ := 1 / 2; let τ : ℝ := 5 / 2; let β : ℝ := 1; let γ : ℝ := 2 * K - 3
    τ - 2 = σ * β ∧ K + 1 - τ = σ * γ := by
  intro σ τ β γ
  constructor <;> (simp only [σ, τ, β, γ]; ring)

end Curing1989III
