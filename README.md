# Gaussian Fusion Preflight

A small research instrument for checking scalar Gaussian fusion expressions before using them in a sensor pipeline. Built around a documented discrepancy between the integral definition and Equation 14 in Liu, Liao and Ferrari's [RESIN paper](https://arxiv.org/abs/2009.06021).

[Open the experiment](https://harsh23kashyap.github.io/gaussian-fusion-preflight/) · [Results and limits](FINDINGS.md) · [Prospective protocol](PROTOCOL.md)

The useful extension is a case-review desk: compare objective curves, re-express a case in different units, inspect weights, check repeated identical evidence, attach a local note and export the underlying case. No author implementation, robot-planning reproduction or improved tracking claim.

## Reproduce

Python3 standard library only; no model or dataset credentials.

```sh
python3 study.py
python3 check.py
python3 -m http.server 4635 --directory web
```

The complete authored result table is saved in `analysis/results.json` and projected unchanged to `web/results.json`. `check.py` independently integrates original densities and does not import `study.py`. First and fresh outputs match byte for byte. See the protocol for fixed inputs, quadrature, tolerances and controls.

## Source

Chang Liu, Zhihao Liao and Silvia Ferrari (2020), *Rumor-robust Decentralized Gaussian Process Learning, Fusion, and Planning for Modeling Multiple Moving Targets*, arXiv:2009.06021v1, CDC 2020. The source PDF is linked, not redistributed. No source paper text or implementation is vendored. The diagnostic concerns the printed mathematics, not author intent.
