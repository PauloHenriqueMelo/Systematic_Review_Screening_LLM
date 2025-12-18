#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Run screening for Review 1: EVE Pathology
"""

import subprocess
import sys
from pathlib import Path

# Get the project root directory
project_root = Path(__file__).parent.parent
config_file = project_root / "config" / "review1_eve_pathology.json"

# Run the generic script with the config file
subprocess.run([sys.executable, str(project_root / "scripts" / "run_review.py"), str(config_file)])
