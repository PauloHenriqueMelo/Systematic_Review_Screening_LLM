# Systematic Review Screening with LLM

An automated screening tool for systematic reviews using Large Language Models (LLMs) via Ollama. This project helps researchers efficiently screen large numbers of scientific articles against predefined eligibility criteria.

## Features

- **Automated Screening**: Use AI models to screen articles based on custom eligibility criteria
- **Multi-Review Support**: Manage multiple systematic reviews simultaneously
- **Flexible Input**: Support for CSV, Excel, and Google Sheets (via URL)
- **Detailed Output**: Get AI decisions with reasoning for each article
- **Comparison Mode**: Compare AI decisions with existing manual decisions
- **Configurable**: Easy JSON-based configuration for each review

## Project Structure

```
Systematic_Review_Screening_LLM/
├── README.md                    # This file
├── requirements.txt             # Python dependencies
├── .gitignore                   # Git ignore rules
│
├── config/                      # Configuration files for each review
│   ├── review1_eve_pathology.json
│   ├── review2_example.json
│   └── review3_example.json
│
├── data/
│   ├── input/                   # Place your input Excel/CSV files here
│   │   ├── review1_eve_pathology/
│   │   ├── review2/
│   │   └── review3/
│   │
│   └── output/                  # Screening results are saved here
│       ├── review1_eve_pathology/
│       ├── review2/
│       └── review3/
│
├── src/                         # Source code (reusable modules)
│   ├── __init__.py
│   ├── screener.py             # Main screening logic
│   └── utils.py                # Helper functions
│
└── scripts/                     # Executable scripts
    ├── run_review.py           # Generic runner (takes config file)
    ├── run_review1.py          # Run review 1
    ├── run_review2.py          # Run review 2
    └── run_review3.py          # Run review 3
```

## Setup

### Prerequisites

1. **Python 3.8+**
2. **Ollama** with a model installed (e.g., `gpt-oss:20b`)

### Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd Systematic_Review_Screening_LLM
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Install and start Ollama:
```bash
# Install Ollama (see https://ollama.ai)
# Pull your desired model
ollama pull gpt-oss:20b

# Start Ollama server (if not already running)
ollama serve
```

## Quick Start

### Option 1: Run a Preconfigured Review

Review 1 (EVE Pathology) is already configured and ready to run:

```bash
python scripts/run_review1.py
```

### Option 2: Configure and Run a New Review

1. **Place your data file** in the appropriate input directory:
   - For Review 2: `data/input/review2/articles.xlsx`
   - For Review 3: `data/input/review3/articles.xlsx`

2. **Edit the configuration file** (e.g., `config/review2_example.json`):
   - Update the `input.path` to your file
   - Customize the `system_prompt` with your eligibility criteria
   - Adjust column mappings if needed

3. **Run the screening**:
```bash
python scripts/run_review2.py
```

### Option 3: Use the Generic Runner

Run any review with its config file:

```bash
python scripts/run_review.py config/review1_eve_pathology.json
```

## Configuration

Each review is configured via a JSON file in the `config/` directory. Here's what each field means:

```json
{
  "review_name": "Your Review Name",
  "review_id": "review_identifier",
  "model": "gpt-oss:20b",              // Ollama model to use
  "ollama_host": "http://localhost:11434",
  "timeout": 120,                      // Request timeout in seconds

  "input": {
    "source_type": "excel",            // "csv", "excel", or "url"
    "path": "data/input/review2/articles.xlsx",
    "sheet_name": 0                    // For Excel files only
  },

  "output": {
    "path": "data/output/review2/results.csv"
  },

  "columns": {
    "title": "Title",                  // Column name for article titles
    "abstract": "Abstract",            // Column name for abstracts
    "id": "ID",                        // Column name for article IDs
    "decision": "Decision"             // Column name for existing decisions (optional)
  },

  "system_prompt": "Your eligibility criteria and instructions..."
}
```

### Input Source Types

1. **Excel File** (`source_type: "excel"`):
   ```json
   "input": {
     "source_type": "excel",
     "path": "data/input/review2/articles.xlsx",
     "sheet_name": 0
   }
   ```

2. **CSV File** (`source_type: "csv"`):
   ```json
   "input": {
     "source_type": "csv",
     "path": "data/input/review2/articles.csv"
   }
   ```

3. **Google Sheets URL** (`source_type: "url"`):
   ```json
   "input": {
     "source_type": "url",
     "path": "https://docs.google.com/spreadsheets/d/e/.../pub?output=csv"
   }
   ```

## Writing Eligibility Criteria

The `system_prompt` field should contain:

1. Clear instructions for the AI
2. Detailed inclusion criteria
3. Detailed exclusion criteria
4. Decision rules for edge cases

**Example structure:**

```
You are a reviewer screening scientific abstracts for inclusion in a systematic review.

Eligibility Criteria:

1. Study Scope
   Include if:
   - [Specific inclusion criteria]

   Exclude if:
   - [Specific exclusion criteria]

2. Population
   Include if:
   - [Population criteria]

   Exclude if:
   - [Population exclusions]

3. Intervention
   Include if:
   - [Intervention criteria]

Decision Rule:
When in doubt, INCLUDE IT (decision = 1).

Return your decision as JSON:
{"decision": 0 or 1, "reason": "<brief explanation>"}
```

## Output Format

The screening results are saved as CSV files with the following columns:

- `Title`: Article title
- `Abstract`: Article abstract
- `ID`: Article identifier (if provided)
- `AI_decision`: 0 (exclude) or 1 (include)
- `Original_Decision`: Original decision (if provided in input)
- `AI_reasoning`: Brief explanation from the AI
- `Differs_from_Original`: Boolean indicating if AI disagrees with original
- `Raw_Output`: Complete AI response

## Usage Examples

### Screen articles from Excel:
```bash
python scripts/run_review2.py
```

### Screen articles from Google Sheets:
```bash
python scripts/run_review1.py
```

### Screen articles with custom config:
```bash
python scripts/run_review.py config/my_custom_review.json
```

## Environment Variables

You can set these environment variables to override defaults:

- `OLLAMA_HOST`: Ollama server URL (default: `http://localhost:11434`)
- `MODEL`: Model name to use (default: `gpt-oss:20b`)

Example:
```bash
export OLLAMA_HOST=http://my-server:11434
export MODEL=llama2:70b
python scripts/run_review1.py
```

## Tips for Best Results

1. **Clear Criteria**: Write explicit, detailed eligibility criteria
2. **Edge Cases**: Specify how to handle ambiguous cases
3. **Test First**: Run on a small sample before processing all articles
4. **Review Results**: Always manually review AI decisions, especially disagreements
5. **Iterate**: Refine your criteria based on initial results

## Troubleshooting

### Connection Error
- Ensure Ollama is running: `ollama serve`
- Check that the model is installed: `ollama list`

### Model Not Found
- Pull the model: `ollama pull gpt-oss:20b`
- Or update your config to use an available model

### Column Not Found
- Check your input file column names
- Update the `columns` section in your config file

### Timeout Errors
- Increase the `timeout` value in your config
- Try a smaller, faster model

## Contributing

Feel free to submit issues or pull requests to improve this tool.

## License

[Your License Here]

## Acknowledgments

- Built with [Ollama](https://ollama.ai) for local LLM inference
- Uses pandas for data processing
- Inspired by the need for efficient systematic review screening
