# VPS pricing research kit

Small, source-linked datasets and offline calculators for comparing published VPS plan prices and advertised hardware. The source pages these figures were read from are collected at https://serverbudget.com.

Every row in data/*.csv is a transcription of a published figure, with its source URL in the source column. Derived columns are arithmetic on those figures, not estimates. No network access is needed to run the tools.

| File | What it contains |
|---|---|
| data/entry-price.csv | Four published entry tiers: memory, vCPU, transfer, SSD, hourly rate and monthly price. |
| data/hardware-per-dollar.csv | Twelve tier rows with vCPU, RAM and storage per dollar for two vendors, plus published storage type. |
| data/provider-comparison.csv | Five entry plans from three providers with promotional monthly price and full spec row. |
| data/hourly-vs-monthly-breakeven.csv | Seven published hourly rates, monthly caps and derived break-even hours. |
| data/decision-matrix.md | Rules that map budget, workload floor and region to a published tier. |
| resources/page-index.md | Index of the public comparison, price and limit pages behind these figures. |
| tools/breakeven.py | Calculates break-even hours from an hourly rate and monthly cap, with a self-test. |
| tools/unit_cost.py | Recomputes per-dollar ratios from the raw columns in any of the CSV files. |

## Verify

```bash
python tools/breakeven.py --self-test
python tools/unit_cost.py data/hardware-per-dollar.csv
```

## Method

- Prices and specs come from public provider pages, each named in the source column of the row.
- A derived value is a division of two published numbers. The exact formula is in the tool that uses it.
- Where a source does not publish a field, the field is left out; no value is invented to fill the gap.
- Disk type unspecified means the source page did not state a disk type.

## License

CC0 1.0. Reuse with or without attribution.
