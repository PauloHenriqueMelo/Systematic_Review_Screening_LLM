#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generic script to run systematic review screening with a config file.
"""

import sys
import json
import os
from pathlib import Path

# Add parent directory to path to import src modules
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.screener import SystematicReviewScreener


def load_config(config_path):
    """Load configuration from JSON file."""
    with open(config_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def main():
    if len(sys.argv) < 2:
        print("Usage: python run_review.py <config_file>")
        print("\nExample:")
        print("  python scripts/run_review.py config/review1_eve_pathology.json")
        sys.exit(1)

    config_path = sys.argv[1]

    if not os.path.exists(config_path):
        print(f"❌ Config file not found: {config_path}")
        sys.exit(1)

    print(f"📄 Loading configuration from: {config_path}")
    config = load_config(config_path)

    print(f"\n{'='*60}")
    print(f"  {config.get('review_name', 'Systematic Review')}")
    print(f"{'='*60}\n")

    # Create screener
    screener = SystematicReviewScreener(config)

    # Prepare input parameters
    input_config = config.get("input", {})
    input_source = input_config.get("path")
    source_type = input_config.get("source_type", "csv")

    # Prepare output parameters
    output_config = config.get("output", {})
    output_path = output_config.get("path", "results.csv")

    # Ensure output directory exists
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Prepare column mappings
    columns = config.get("columns", {})

    # Run screening
    kwargs = {}
    if columns.get("title"):
        kwargs["title_col"] = columns["title"]
    if columns.get("abstract"):
        kwargs["abstract_col"] = columns["abstract"]
    if columns.get("id"):
        kwargs["id_col"] = columns["id"]
    if columns.get("decision"):
        kwargs["decision_col"] = columns["decision"]

    # Add sheet_name for Excel files
    if source_type == "excel" and "sheet_name" in input_config:
        kwargs["sheet_name"] = input_config["sheet_name"]

    screener.run(input_source, output_path, source_type=source_type, **kwargs)

    print(f"\n✅ Screening complete!")


if __name__ == "__main__":
    main()
