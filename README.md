# SOD-Matrix
SOD Matrix

Getting started
- Use the included template and script to generate a sample SOD matrix.

Example:
```bash
python3 tools/generate_sod.py --users templates/users_roles_template.csv \
	--rules data/default_sod_rules.csv --out out/sod_matrix.csv
```

The repository currently contains templates and a simple generator; provide your
own `users->roles` CSV to run a real analysis.
