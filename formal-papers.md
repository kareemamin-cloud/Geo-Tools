# Machine-checked maths behind our modelling code

[DeepMind Formal Papers](https://github.com/google-deepmind/formal-papers) is an open collection of research mathematics and computer science re-written in **Lean 4**, where the proof checker verifies every step. The papers themselves sit in repositories sharded by publication period; the reusable definitions and theorems sit in `PaperLib`, inside the repository linked above.

We do not run Lean. What we take from it is the **statement**: each entry below is a theorem about the exact quantity our code computes, with the file that proves it and the declaration names to cite. When a result has to be defended (a variogram that has to be admissible, an interpolant that has to have a solution, an error that has to be bounded), this is the reference instead of "it worked on our data".

Every citation below is checked by `check_formal_papers.py`, which fails if the module moved, the declaration disappeared, or the file contains a `sorry` or a `megatheorem` axiom.

License of the collection: Apache-2.0.

---

## 1. A variogram is admissible exactly when it is conditionally negative definite

**Our code:** variogram model fitting, and every kriging weight that follows from it.

**Lean:** `PaperLib/Statistics/Spatial/KrigingVariogramBLUP/IntrinsicVariogramKriging.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/Statistics/Spatial/KrigingVariogramBLUP/IntrinsicVariogramKriging.lean

**Proved:** `IsConditionallyNegDefVariogram`, `centeredGramKernel`, `schoenberg_cnd_iff_expNegGaussian_pd`, `simpleKriging_uniqueBLUP_schurVariance`, `ordinaryKriging_lagrangeUnbiased_blup`

**What it buys:** the condition a fitted model has to satisfy to be a legitimate variogram (sum of weights zero, quadratic form non-positive), Schoenberg's equivalence that turns it into a positive semidefinite Gram kernel, and the proof that the kriging weights we solve are the unique best linear unbiased predictor, not just a plausible weighted average. The Lagrange system our solver assembles is the KKT system in `ordinaryKriging_lagrangeUnbiased_blup`.

**Limit:** finite index sets of distinct points, real values, no measurement error term in the model.

## 2. The five model families we fit, already checked

**Our code:** the model dropdown in the variogram module.

**Lean:** `PaperLib/Statistics/Spatial/VariogramKriging/SchoenbergVariogramKriging.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/Statistics/Spatial/VariogramKriging/SchoenbergVariogramKriging.lean

**Proved:** `gaussianSemivariogram`, `exponentialSemivariogram`, `powerSemivariogram`, `maternSemivariogram`, `nuggetSemivariogram`, `schoenberg_cnd_iff_exp_posDef`, `ordinaryKriging_kkt_eq`, `ordinaryKriging_isBLUE_exactInterpolant`, `simpleKriging_isBLP`

**What it buys:** Gaussian, exponential, power, Matérn and nugget models are defined and proved to be valid variograms, and ordinary kriging is proved to be the BLUE and to interpolate the samples exactly. If a model is on that list, its admissibility is not something we have to argue.

**Limit:** spheroidal, which our code also fits, is **not** in the collection (searched for "spheroidal" and "variogram" across the repository: nothing). Its admissibility has to be shown from the criterion in entry 1, or dropped.

## 3. Ordinary kriging predictor, kriging variance, and the fit of mean and variance

**Our code:** the ordinary kriging block model: estimate per block, kriging variance map, and the calibration of mean and sill.

**Lean:** `PaperLib/Statistics/Bayesian/OrdinaryKriging.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/Statistics/Bayesian/OrdinaryKriging.lean

**Proved:** `simpleKrigingMean`, `simpleKrigingVar`, `ordinaryKrigingMean`, `ordinaryKrigingVarMLE`, `constMeanMvnPDF_le_ordinaryKriging`, `simpleKrigingMean_col_eq`

**What it buys:** the predictor and variance we compute are defined exactly as our formulas, the estimator interpolates at the sample sites (`simpleKrigingMean_col_eq`), and fitting mean and variance by maximum likelihood is proved to be the global maximum, with uniqueness (`constMeanMvnPDF_le_ordinaryKriging`). That is the justification for calibrating on the likelihood rather than on a hand-tuned sill.

**Limit:** the variance parameter is fitted, the variogram range and model shape are not; our range search is outside this result.

## 4. Anisotropic kriging (the rotated ellipsoid we actually use)

**Our code:** anisotropy ratios and rotation in the variogram search.

**Lean:** `PaperLib/Statistics/Bayesian/GaussianKriging.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/Statistics/Bayesian/GaussianKriging.lean

**Proved:** `ardGaussianCov`, `ardGaussianCorr`, `ardGaussianMatrix`, `ardSimpleKriging`, `ardOrdinaryKriging`

**What it buys:** a per-axis (ARD) squared-exponential covariance is proved strictly positive definite on distinct points, and simple and ordinary kriging are specialised to it without extra determinant hypotheses. This is the one place in the collection where anisotropy is formalised, and it covers exactly the case of three different ranges along three axes.

**Limit:** the ARD form is axis-aligned per coordinate. A general rotated ellipsoid is a linear change of coordinates away, but that rotation step is not itself formalised.

## 5. The RBF interpolant is never singular (Micchelli)

**Our code:** the implicit surface builder that fits a scalar field through contact points, then extracts the surface as its zero level set.

**Lean:** `PaperLib/NumericalAnalysis/ScatteredData/MicchelliNonsingular.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/NumericalAnalysis/ScatteredData/MicchelliNonsingular.lean

**Proved:** `isUnit_multiquadricNodalMatrix`, `existsUnique_multiquadricNodalCoeffs`, `multiquadricInterpolant_apply_node`, `isStrictlyCPD_neg_multiquadric`

**What it buys:** Micchelli's 1986 theorem: the multiquadric matrix built from pairwise distinct points is invertible even though the kernel is **not** positive semidefinite. That is the guarantee that our surface solve has one and only one solution on any set of distinct contacts, so a singular matrix in the field means a duplicate or coincident contact point in the data, not a numerical failure.

**Limit:** distinct points required. Coincident contacts (same collar, same depth) break the hypothesis, which matches what we see in the data.

## 6. Wendland C2: compact support, strictly positive definite, C²

**Our code:** the local / sparse interpolant for large contact sets, where a global solve is too big.

**Lean:** `PaperLib/NumericalAnalysis/Interpolation/RadialKernel/WendlandC2.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/NumericalAnalysis/Interpolation/RadialKernel/WendlandC2.lean

**Proved:** `wendlandC2Kernel`, `isStrictlyPosDefKernel_wendlandC2Kernel`, `posDef_kernelMatrix_wendlandC2Kernel`, `contDiff_wendlandC2Kernel`

**What it buys:** the kernel is compactly supported (so the matrix is sparse and the solve scales), strictly positive definite on distinct points (so the system is well posed), and C² (so the surface has continuous curvature, which is the "smooth, no wrinkles" requirement). The file also proves the sharpness: the profile is not C³, so the smoothness claim is exact and not oversold.

**Limit:** C² is the strongest of the compactly supported family shown here; if we need C⁴ or C⁶ we would have to cite the other Wendland modules in the same folder.

## 7. Interpolation error bounded by the hole spacing

**Our code:** the accuracy gate. "Contacts matched to the millimetre" needs a bound, not a visual check.

**Lean:** `PaperLib/NumericalAnalysis/ScatteredData/PowerFunctionBound.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/NumericalAnalysis/ScatteredData/PowerFunctionBound.lean

**Proved:** `exists_powerFunction_le_fillDistance_rpow_uniform`, `exists_powerFunction_le_fillDistance_rpow`, `exists_powerFunction_le_fillDistance_pow`

**What it buys:** the interpolation error at a point is bounded by a constant times the fill distance (the radius of the largest empty ball between data points) raised to the smoothness order. This turns "the surface is accurate where we have holes" into something computable: measure the fill distance in the model volume, and the bound follows. It is the natural gate for our delivery check, and it is the statement behind "densify the holes where the spacing is too wide".

**Limit:** the bound is existence of a constant, not a value. It tells us the rate, not the number to put in a tolerance.

## 8. Gradient error bound, which is what dip constraints need

**Our code:** dip and azimuth entered as gradient constraints on the implicit field.

**Lean:** `PaperLib/NumericalAnalysis/ScatteredData/DerivativeErrorBound.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/NumericalAnalysis/ScatteredData/DerivativeErrorBound.lean

**Proved:** `exists_fderivWithin_norm_sub_le_fillDistance`, `exists_multiDerivWithin_sub_le_fillDistance`, `exists_multiDerivWithin_sub_le_fillDistance_gaussian`

**What it buys:** the same fill-distance bound for derivatives of the interpolant, first order and higher. Since a dip reading constrains the gradient of the scalar field, this is the theorem that says how wrong the modelled dip can be given the spacing of the constraints. Without it, a dip constraint is an assertion; with it, the error is bounded by the data spacing.

**Limit:** interior cone condition required, so the bound degrades near the model boundary. Do not quote it for a surface clipped at the edge of the data.

## 9. Thin plate spline: minimum bending energy, plus a per-triangle error bound

**Our code:** the smooth surface option (the one that has to look like Leapfrog's surfaces).

**Lean:** `PaperLib/NumericalAnalysis/Approximation/PolyharmonicSpline/ThinPlateError.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/NumericalAnalysis/Approximation/PolyharmonicSpline/ThinPlateError.lean

**Proved:** `beppoLeviSeminorm_sub_tps_le`, `beppoLeviSeminormSq_eq_add_sub_tps`, `tps_triangle_error_bound`, `tps_triangle_error_bound_of_continuous`

**What it buys:** Duchon's minimal seminorm property, that the thin plate spline through the contacts has the least bending energy of any interpolant in the Beppo Levi space. That is the formal content of "smoothest surface that still honours every contact". The triangle bound gives a local error estimate on the extracted mesh, which is the form we can actually evaluate per triangle.

**Limit:** planar (2D thin plate). The 3D biharmonic analogue is not this theorem.

## 10. Moving kriging and radial point interpolation are the same system

**Our code:** local estimation inside a moving neighbourhood, and the shape functions we use to keep the interpolant reproducing a constant.

**Lean:** `PaperLib/NumericalAnalysis/Interpolation/MovingKriging.lean`
https://github.com/google-deepmind/formal-papers/blob/main/PaperLib/NumericalAnalysis/Interpolation/MovingKriging.lean

**Proved:** `isUnit_rpiSaddleMatrix_of_isStrictlyCPD`, `isUnit_rpiSaddleMatrix_iff_isUnit_krigingGram`, `sum_rpiShapeVec_eq_one`, `rpiShapeVec`

**What it buys:** the saddle-point system of radial point interpolation is invertible exactly when the kriging Gram matrix is, so a local kriging estimator and a local RPI interpolant are the same linear system written twice. The shape functions sum to one, which is the partition-of-unity property that stops a local interpolant from drifting between neighbourhoods.

**Limit:** the equivalence is stated for the saddle system; the neighbourhood selection rule (how we choose the moving window) is our own and has no formal counterpart.

---

## Searched and not used

- **Classical empirical variogram** from irregular sample pairs: only an extremal/tail variogram for multivariate Pareto fields exists (`PaperLib/Statistics/HighDimensional/EmpiricalVariogram.lean`), which is not the estimator we compute. Nothing to cite for gamma(h) itself.
- **Marching cubes / isosurface extraction:** no formalisation. Searched "MarchingCubes" across the repository: zero hits. Our mesh extraction from the implicit field has no formal backing, so it stays on test data and visual checks.
- **Fault networks and cross-cutting order:** nothing found. Our fault logic is not covered.
- **Spheroidal variogram:** not present, see entry 2.

## What a Lean proof does and does not give us

- The kernel checks the **proof**, not the **statement**. The collection is AI-generated and less curated than Mathlib, and it says so itself: definitions and theorem statements can misstate or oversimplify the intended mathematics even when every step checks. Read the statement before citing it; a name that looks right is not evidence.
- Some declarations are **megatheorems**: statements of published results backed by a private axiom, unproved. `check_formal_papers.py` fails on any module containing one, so nothing in this list rests on an unproved statement.
- The collection reports that in about 4% of its papers a formalisation found key results of the source paper refuted as stated. That is a useful reminder of what this layer is for: a check on statements, not a replacement for reading them.
- What the checker proves: the module exists, the declaration exists, there is no `sorry` and no megatheorem. It does **not** prove the statement matches our use. That judgement is ours and is written in the "Limit" line of each entry.

## Running the check

```
python3 check_formal_papers.py
```

Needs network access. Exits 0 when every citation resolves cleanly, 1 with the list of failures otherwise. Run it before quoting any of this in a report, and after any upstream change.
