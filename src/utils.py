#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Utility functions for systematic review screening.
"""

import re
import html
import pandas as pd


TAG_RE = re.compile(r"<[^>]+>")


def strip_html(s):
    """Remove HTML tags and unescape HTML entities."""
    if not isinstance(s, str):
        return ""
    return TAG_RE.sub("", html.unescape(s)).strip()


def find_col(df, names):
    """
    Find a column in a DataFrame by trying multiple name variations.

    Args:
        df: pandas DataFrame
        names: list of possible column names

    Returns:
        The actual column name if found, None otherwise
    """
    low = {c.lower(): c for c in df.columns}
    for n in names:
        if n.lower() in low:
            return low[n.lower()]
    return None


def load_data_from_csv(csv_path):
    """Load data from a CSV file."""
    return pd.read_csv(csv_path)


def load_data_from_excel(excel_path, sheet_name=0):
    """Load data from an Excel file."""
    return pd.read_excel(excel_path, sheet_name=sheet_name)


def load_data_from_url(url):
    """Load data from a URL (CSV or Google Sheets export)."""
    return pd.read_csv(url)


def save_results(results, output_path):
    """Save screening results to a CSV file."""
    df = pd.DataFrame(results)
    df.to_csv(output_path, index=False)
    return output_path
