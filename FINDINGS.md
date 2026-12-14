# Gaussian Fusion Preflight

A bounded companion diagnostic to Liu, Liao and Ferrari's RESIN (CDC 2020), not a reproduction of its author code or robot-planning results.

## Actual results

108 authored scalar cases: 36 distribution pairs expressed in three unit scales. The 99 non-identical cases all lose integral-defined Chernoff information when minimizing the expression printed in Equation 14 rather than maximizing the integral definition printed above it. Nine identical controls have zero distinguishing information. Endpoint selection is a structural consequence of the nonnegative printed expression, not an observed robotics failure rate.

Simply changing minimization to maximization does not resolve the full discrepancy: that sensitivity control changes its grid-optimal weight with units in 21/36 pairs, with maximum spread 0.362. The integral definition stays invariant. Each curve has independent vertical normalization in the application; its height must not be compared across objectives.

Five separate identical-input algebra cases show that entropy-tempered pooling can widen or narrow variance depending on the prior/posterior variance ratio. A normalized-exponent control preserves identical-input variance. These methods have different semantics; no overall algorithm superiority or adaptive-weight coverage theorem is established.

## Validation

Frozen protocol/implementation precedes first outputs in private history. Independent original-density Simpson quadrature (8,192 panels), midpoint identity, unit checks and repeated-input identities pass. 540 quadratures; maximum error recorded for optimum/endpoints 3.56e-15. First and fresh result/check files are byte-identical. Source PDF SHA256: 05be49d50c08b0ed5a21f98cab7a87d02eb51bba16a8b3cb7d38d64531a4881f. Text all619lines read and physicalpage5 inspected. Other source figures not fully inspected/digitized.

## What is unresolved

Whether the printed expression is a typo, how the authors implemented it, and its effect on their full simulations are unverified. No author code was executed. Scalar Gaussian checks do not establish network consistency, robot performance, real sensor calibration, or safety. Finite-grid weights are approximate; ties and identical controls are retained. No real-world dataset or human evaluation. The next substantive step would be an author-confirmed implementation and matched GP/network benchmarks before any broader conclusion.
