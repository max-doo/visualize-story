#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Compile all narrative storylines into the unified storylines/ directory.
Produces:
  - storylines/<storyname>/<storyname>_storyline.html
  - storylines/index.html (homepage dashboard)
Also maintains backward compatibility with test_outputs/.
"""

import shutil
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

datasets = [
    ("storylines/hundred_years/story_data.json", "storylines/hundred_years/hundred_years_storyline.html", "test_outputs/hundred_years/storyline.html"),
    ("storylines/three_body/story_data.json", "storylines/three_body/three_body_storyline.html", "test_outputs/three_body/storyline.html"),
    ("storylines/shawshank/story_data.json", "storylines/shawshank/shawshank_storyline.html", "test_outputs/shawshank/storyline.html"),
    ("storylines/long_season/story_data.json", "storylines/long_season/long_season_storyline.html", "test_outputs/long_season/storyline.html")
]

for data_p, out_p, compat_p in datasets:
    cmd = ["python", "visualize-story/scripts/build_storyline.py", "--data", data_p, "--output", out_p]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(f"=== {data_p} -> {out_p} ===")
    print(res.stdout.strip())
    if res.returncode != 0:
        print("ERROR:", res.stderr.strip())
    else:
        # Maintain backward compatibility for test_outputs/
        compat_path = Path(compat_p)
        compat_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(out_p, compat_path)

# Explicitly ensure dashboard is refreshed
cmd_dash = ["python", "visualize-story/scripts/build_dashboard.py", "--storylines-dir", "storylines"]
res_dash = subprocess.run(cmd_dash, capture_output=True, text=True, encoding="utf-8")
print("=== Refreshing Dashboard ===")
print(res_dash.stdout.strip())
