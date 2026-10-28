# Reproduction and verification

## Environment
Use Python 3.12 and the exact dependencies in `requirements-lock.txt`. Run the following commands from the repository root in a clean environment. The full training run can be expensive. Make a copy of `outputs/validation` before rerunning experiments; the runner writes into that folder.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-lock.txt
python scripts/verify_checksums.py
python scripts/verify_results.py
PYTHONPATH=src python -m pytest -q tests/test_af_v3_e0.py tests/test_af_v3_e1_preflight.py tests/test_af_v4_development.py
# To regenerate the separate validation experiment (writes outputs):
PYTHONPATH=src python scripts/run_validation.py
```

The verifier requires 480 seed–policy–setting summaries, 115,200 packet records, 120 checkpoints and reproduces paired confidence intervals and Holm-adjusted tests. It is a stored-data consistency check, not proof of independent retraining. The training script uses the 30 seeds 41001–41030. Runtime validation on an independent machine and exact environment reproduction are not yet established.
