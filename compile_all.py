import subprocess

datasets = [
    ("test_outputs/hundred_years/story_data.json", "test_outputs/hundred_years/timeline.html"),
    ("test_outputs/three_body/story_data.json", "test_outputs/three_body/timeline.html"),
    ("test_outputs/shawshank/story_data.json", "test_outputs/shawshank/timeline.html"),
    ("test_outputs/long_season/story_data.json", "test_outputs/long_season/timeline.html")
]

for data_p, out_p in datasets:
    cmd = ["python", "narrative-timeline/scripts/build_timeline.py", "--data", data_p, "--output", out_p]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(f"=== {data_p} -> {out_p} ===")
    print(res.stdout.strip())
    if res.returncode != 0:
        print("ERROR:", res.stderr.strip())
