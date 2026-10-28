# Evidence inventory and interpretation

- `data/historical_af_v3`: original frozen confirmatory experiment (including failed joint superiority).
- `data/historical_af_v4`: subsequent development experiment and selection record; it is not confirmatory.
- `outputs/validation/seed_summary.csv`: 480 seed-by-policy-by-setting outcome summaries.
- `outputs/validation/episode_metrics.csv.gz`: 115,200 packet-level records.
- `outputs/validation/paired_analysis.csv`: paired comparisons, 95% confidence intervals and adjusted p-values.
- `outputs/validation/checkpoints`: model state dictionaries for 30 seeds and four arms.
- `outputs/validation/training_log.csv`: recorded training logs.
- `outputs/validation/execution_status.json`: execution status and metadata.

The historical confirmatory and development stages must be interpreted separately from later validation experiments. Neither a failure to reject a null nor apparent superiority in a later exploratory comparison is proof of a method-wide advantage. No physical radio/current validation is claimed by this package.
