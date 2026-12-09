# The Unfinished Social Republic: 1848, Fascism and Public Ownership

The paper splits a thesis linking 1848, fascism, the world wars and public ownership into five propositions and tests each: against the French, German, Austrian and Swiss legal texts of 1848; against interwar democratic breakdown in the Boix-Miller-Rosato data under a coding protocol fixed in advance; against the biographical record of Klara Hitler's illness; against central tax shares of GDP across both world wars in the Andersson-Brambor data; and through an exact accounting comparison of a turnover tax, a profit tax and an equity share, confronted with the official accounts of Singapore, Norway and China.

[Read the paper](https://piatra.institute/papers/unfinished-social-republic.pdf)

## Build

```bash
uv run build.py          # -> paper/PAPER.pdf  (vendored canonical recipe)
```

## Simulation

See `simulation/README.md`. In short:

```bash
cd simulation
uv sync
uv run python fetch_data.py      # downloads the Andersson-Brambor archive and checks SHA-256 hashes
uv run pytest -q
uv run python run_all.py         # writes output/results.json and paper/figures/results.png
```

## Claims

```bash
uv run --with pyyaml python scripts/mkclaims.py        # regenerates claims.yaml from the manuscript and results
uv run --with pyyaml python scripts/audit_numerals.py  # every numeral in the body must be bound
```

Sources inspected, and the limits of each use, are listed in `sources.md`; findings by source tier in `research.md`.
