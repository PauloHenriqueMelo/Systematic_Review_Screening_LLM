# Review 3 Input Data

Place your Excel (.xlsx) or CSV files here for Review 3.

## Expected File Format

Your file should contain at least the following columns:
- **Title**: Article title
- **Abstract**: Article abstract
- **ID** (optional): Unique identifier for each article
- **Decision** (optional): Existing manual decision for comparison

## Steps

1. Place your file here (e.g., `articles.xlsx`)
2. Update the config file: `config/review3_example.json`
   - Set `input.path` to your file name
   - Update `columns` to match your column names
   - Customize the `system_prompt` with your eligibility criteria
3. Run: `python scripts/run_review3.py`

Results will be saved to: `data/output/review3/results.csv`
