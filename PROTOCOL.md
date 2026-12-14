# Prospective protocol — Gaussian fusion preflight

Freeze this document and implementation before computing outcomes. Author-independent scalar diagnostic of a printed mathematical expression, not RESIN implementation reproduction or a claim about author intent.

Inputs: va,vb in {0.25,1,4}, mean a=0, mean b in {0,.5,2,5}; scales s in {.1,1,10}, transforming means by s and variances by s². 36 base pairs, 108 scaled cases. Weights {0,.001,...,1}. Earliest grid index wins exact ties.

Three objectives: (1) negative log integral of p_a^w p_b^(1-w), evaluated analytically by completing the square and maximized; (2) the covariance-mixture expression printed in RESIN Equation 14, minimized as printed; (3) the same printed expression maximized as a direction-only sensitivity analysis. Do not call (3) a corrected author algorithm. At the analytic maximizing weight independently integrate the original Gaussian density product using composite Simpson, 8192 panels, bounds min(means)-12 max(sd) to max(means)+12 max(sd). Absolute C tolerance 1e-7. Check endpoints and midpoint too.

Primary diagnostic: count distinct pairs where the printed minimum has smaller integral-defined information than the integral-defined maximum, tolerance 1e-10. Identical pairs are controls and excluded from that denominator. Also report all ties and individual cases. Secondary: maximum change in direction-only maximizing weight across scales, 1e-6 tolerance. Units are a re-expression of the same distribution; correct integral objective is invariant.

Repeated-information check, separate algebraic demonstration: identical unit-variance, zero-mean experts with prior/posterior variance ratio R in {1.25,2,4,16,64}; beta=.5 log R. Under Equation 13 entropy-tempered pooling variance=1/beta, independent of w. A normalized exponent control leaves variance 1. This is not a full implementation-consistency proof and does not establish coverage under adaptive weights. Report both widening and narrowing cases, not just overconfidence.

No inference on populations, no p-values, no optimization beyond the fixed grid, no post-result changes to the primary. Save first results before fresh reproduction. Independent checker may use numerical integration and endpoint/scale/idempotence identities without importing implementation. Any failures and amendments remain explicit. Public application is a review/preflight desk, not a certification or live robot control tool.
