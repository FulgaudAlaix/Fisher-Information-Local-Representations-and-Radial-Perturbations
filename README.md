# Dimension thresholds for Fisher information along heat flow

**Local representations and radial perturbations**

[Read the original PDF](https://github.com/FulgaudAlaix/Exact-Finite-Order-Interpolation-of-Entropy-Power-Along-Gaussian-Heat-Flow/blob/6465e17f9d66ada4501f4b09a9dbfecce13a5e31/Heat-Thresholds.pdf) · [First PDF commit 6465e17](https://github.com/FulgaudAlaix/Exact-Finite-Order-Interpolation-of-Entropy-Power-Along-Gaussian-Heat-Flow/commit/6465e17f9d66ada4501f4b09a9dbfecce13a5e31) · 2026-12-12 17:46:45 UTC

**Paper II of III** · Manuscript dated 2026-12-13. AI-generated research draft for independent review. The manuscript has not been peer reviewed and makes no priority claim.

The paper separates three questions about Fisher information under Gaussian noise. It proves a dimension-dependent convexity bound for arbitrary inputs, determines the limits of a local proof method, and identifies the first negative compactly supported radial log perturbation.

For a random vector X and independent standard Gaussian Z, let I(t) denote the Fisher information of X + √t Z. We study ordinary convexity in the noise variance t > 0. The symbol d∗ denotes the smallest dimension in which some input has I″(t) < 0 at some positive time.

## Results and methods

1. **Localization of the sign problem · §2**  
   In each fixed dimension, a probability law with I″(t) < 0 at some positive time exists if and only if a smooth compactly supported log perturbation u has J_d[u] < 0. The equivalence is unrestricted. Periodic repetition can destroy radial symmetry.

2. **Quantitative convexity through dimension 9 · Theorem A**  
   For every input and every positive time in dimensions 1–9, I I″ ≥ (I′)²/10. For dimensions 2–9 the individual constants are 0.91, 0.81, 0.70, 0.59, 0.47, 0.34, 0.22 and 0.10, respectively. They are certified lower bounds with no claim of optimality.

3. **Variable coefficients and exact checks · §§3–5**  
   Two coefficient functions of the scale-invariant quantity Δu/|∇u|² enter a weighted divergence identity. The proof treats zero gradients separately. Splitting tensors along and across the gradient reduces positivity to a one-variable problem certified by 32 polynomial tests.

4. **Sharp limit of local representations · Theorem B**  
   A continuous pointwise nonnegative function of the value of u and finitely many derivatives, with no explicit position dependence, integrates against exp(u) to J_d[u] for all smooth compactly supported u exactly when d ≤ 9. Oscillations remove derivatives above order three. A comparison of boundary terms in dimensions 10 and 2 gives the obstruction.

5. **The first negative radial log perturbation · Theorem C**  
   The smallest dimension permitting J_d[u] < 0 for radial smooth compactly supported u is 41. Here exp(u) equals one outside a compact set. The proof combines an exact negative profile with a logarithmic radial coordinate, piecewise quadratic corrections and 248 polynomial tests covering dimensions 10–40.

6. **Radial heat densities · Theorem C**  
   Every radial heat density in dimension at most 40 has I″(t) ≥ 0 at the time of radiality, without monotonicity or log-concavity assumptions. A compactly supported log perturbation does not itself define a probability density on the full space. The draft leaves the sharp threshold for radial probability laws undetermined.

### Precise scope

For a log profile u the signed integral is J_d[u] = ∫ exp(u) (‖∇³u‖² − 2 tr((∇²u)³)) dx over the full space. At a positive heat time I″(t) = J_d[log fₜ]. The negative calculation inside a ten-dimensional ball has nontrivial boundary data. It does not furnish a whole-space counterexample.

Paper II gives 10 ≤ d∗ ≤ 41. Paper III lowers the upper endpoint to 22. The value 10 marks the first failure of the local representation in equation (5). The value 41 is sharp for compactly supported radial perturbations of a constant background. The unrestricted threshold remains open in this series.

## Reproduction

Extract [Heat-Thresholds-Source.zip](Heat-Thresholds-Source.zip) and run these commands inside its Heat-Thresholds folder with Python 3.9 or later. The main scripts use the standard library. Keep radial_coefficients.json beside the scripts. The archive also includes optional symbolic checks.

```sh
python3 verify_heat9.py
python3 verify_boundary.py
python3 verify_radial.py
```

## 中文导读

**热流下费舍尔信息的维数门槛——局部表示与径向扰动**

本稿由 AI 生成，尚待独立审阅，未经同行评审。上方时间为首次包含 PDF 的 Git 提交时间。

1. **把概率问题化为局部积分 · 第 2 节**  
   固定维数后，存在某输入在正时刻使 I″(t) < 0，等价于存在光滑紧支撑的对数扰动 u 使 J_d[u] < 0。这个等价命题允许任意对称性，构造中的周期复制可能破坏径向对称性。

2. **任意分布至九维的定量凸性 · 定理 A**  
   一至九维的任意输入在所有正时刻都满足 I I″ ≥ (I′)²/10。二至九维分别得到 0.91、0.81、0.70、0.59、0.47、0.34、0.22、0.10 的下界。这里没有主张常数最优。

3. **变系数分部积分与精确核验 · 第 3–5 节**  
   让加权散度恒等式中的两个系数依赖尺度不变量 Δu/|∇u|²，单独处理梯度为零处。沿梯度及其正交方向分解张量，将非负性化为单变量问题，并用 32 项多项式检验核验。

4. **非负局部表示的精确边界 · 定理 B**  
   对所有光滑紧支撑 u，能找到连续、逐点非负、只依赖 u 及有限阶导数、并且不显含位置的函数，使其以 exp(u) 为权的积分等于 J_d[u]，当且仅当 d ≤ 9。高频振荡消去三阶以上的依赖，十维球和二维圆的边界项比较给出障碍。

5. **径向紧支撑对数扰动的精确门槛 · 定理 C**  
   在紧集外 exp(u) 恒为 1 的背景下，使 J_d[u] < 0 的光滑径向紧支撑 u 首次出现于 41 维。证明结合精确负剖面、对数半径、分段二次修正和覆盖 10 至 40 维的 248 项多项式检验。

6. **径向热密度的凸性 · 定理 C**  
   在不超过 40 维时，只要考察时刻的热密度具有径向对称性，就有 I″(t) ≥ 0，无须单调性或对数凹性。紧支撑对数扰动取指数后在全空间不可积，稿件没有确定径向概率分布首次失效的精确维数。

对数剖面的符号积分为全空间上的 J_d[u] = ∫ exp(u) (‖∇³u‖² − 2 tr((∇²u)³)) dx。正时刻有 I″(t) = J_d[log fₜ]。十维球内的负积分在球面留有非零边界数据，不能直接得到全空间反例。

三篇合读，一般情形的首个失效维数暂定范围为 10 ≤ d∗ ≤ 22。十至二十一维仍待判定。

## Companion papers

- [Paper I · Fisher information need not be convex along the heat flow](https://github.com/FulgaudAlaix/Dimension-Thresholds-for-Fisher-Information-Convexity-Along-the-Heat-Flow/blob/09acfdc61177b7a99b27442f88f92fc53c1e427e/Heat-Flow.pdf)
- [Paper III · Overlapping Poisson profiles and failure of Fisher convexity in dimension 22](https://github.com/FulgaudAlaix/Overlapping-Poisson-profiles-and-failure-of-Fisher-convexity-in-dimension-22/blob/788b9e10c2325d0ee16243fe89b9b08c5bf615b5/Poisson22.pdf)

The links above point to the files in their first PDF commits. These dates document version history. They do not establish independent priority or the exact time of first public access.
