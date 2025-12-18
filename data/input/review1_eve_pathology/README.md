# Review 1: EVE Pathology Input Data

This review is configured to load data from a Google Sheets URL.

Current configuration uses:
```
https://docs.google.com/spreadsheets/d/e/2PACX-1vROIom_vtF03R2eYcG-Xm1GOD-K2gzaZEhJm2IcoNojtgvwNDD5F-k97tvCsumNeMLIP-fyTO1hqFDj/pub?gid=1891492119&single=true&output=csv
```

## To Use a Local File Instead

If you want to use a local Excel or CSV file:

1. Place your file here (e.g., `articles.xlsx`)
2. Update `config/review1_eve_pathology.json`:
   ```json
   "input": {
     "source_type": "excel",
     "path": "data/input/review1_eve_pathology/articles.xlsx",
     "sheet_name": 0
   }
   ```
3. Run: `python scripts/run_review1.py`

Results will be saved to: `data/output/review1_eve_pathology/results.csv`
