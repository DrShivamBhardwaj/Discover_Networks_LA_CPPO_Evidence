# Reproduction and verification

## Environment
Use Python 3.12 and the exact dependencies in `requirements-lock.txt`. Run the following commands from the repository root in a clean environment. The full training run can be expensive. Make a copy of `outputs/validation` before rerunning experiments; the runner writes into that folder.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python scripts/verify_checksums.py
python scripts/verify_results.py
# Historical preflight uses the extracted stage directory described below.
# To regenerate the separate validation experiment (writes outputs):
PYTHONPATH=src python scripts/run_validation.py
```

The verifier requires 480 seed–policy–setting summaries, 115,200 packet records, 120 checkpoints and reproduces paired confidence intervals and Holm-adjusted tests. It is a stored-data consistency check, not proof of independent retraining. The training script uses the 30 seeds 41001–41030. Runtime validation on an independent machine and exact environment reproduction are not yet established.

## Historical stages and Section 4 replay

Download LA_CPPO_Research_Evidence_v1.zip and LA_CPPO_Provenance_and_Replay_v1.zip from the [versioned research release](https://github.com/DrShivamBhardwaj/Discover_Networks_LA_CPPO_Evidence/releases/tag/la-cppo-evidence-v1). Extract the evidence archive first, then overlay the companion in the same directory. From that directory run the following with Python 3.12.14 on CPU.

```bash
python -m pip install -r section4-cpu-requirements.txt
python -m pytest -q v3/tests/test_af_v3_e1_preflight.py
python section4/check_section4.py v3 replay
python audit/analyze.py
```

The historical training versions are recorded separately in audit/v3_runtime.json and audit/v4_runtime.json. The companion README gives the figure input map.
