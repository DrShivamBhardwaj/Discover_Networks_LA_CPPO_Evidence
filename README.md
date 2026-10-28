# Permutation-Equivariant Local-Attention Constrained Routing for IoT Wireless Sensor Networks

Research implementation, frozen experiment outputs, controls, and verification materials for a manuscript being prepared for Discover Networks.

## Repository map

| Directory | Purpose |
| --- | --- |
| `src/wsn_sim/` | Simulation, policy, routing and training modules |
| `configs/` | Frozen configuration inputs |
| `data/historical_af_v3/` | Confirmatory records |
| `data/historical_af_v4/` | Development records |
| `outputs/validation/` | Later validation trajectories, summaries, checkpoints, and analyses |
| `scripts/` | Analysis verification and experiment rerun scripts |
| `tests/` | Stage-specific regression checks |
| `requirements-lock.txt` | Dependency lock |
| `SHA256_MANIFEST.json` | Content-level SHA-256 checksums |

See [REPRODUCE.md](REPRODUCE.md) for commands and [RESULTS_GUIDE.md](RESULTS_GUIDE.md) for outcome interpretation.

## Scientific limitations
The historical AF-v3 joint-superiority test failed. AF-v4 is development-stage evidence. All conclusions must respect the distinction between confirmatory and later exploratory evidence. The package contains simulated data and does not establish physical RF/current efficiency, hardware security, or deployment readiness. Historical bitwise retraining has not been demonstrated.

## Release status
This is a private working repository, not a deposited archival DOI release. Researchers and reviewers can request authorized access. Scientific overlap and provenance must be accurately declared where journal policy requires it.
