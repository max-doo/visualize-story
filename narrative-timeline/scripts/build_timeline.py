#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Timeline Compiler / Builder (SOP V3.0)
Injects validated story dataset into the HTML interactive template to produce
a production-grade, 100% self-contained standalone HTML visualization application.
"""

import sys
import json
import argparse
from pathlib import Path
from validate_timeline import validate_dataset

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_TEMPLATE_PATH = SCRIPT_DIR.parent / 'assets' / 'template.html'

def build_timeline_html(data_or_path, output_path, template_path=None, skip_validation=False):
    """
    Compiles dataset into standalone HTML file.
    """
    # 1. Load Data
    if isinstance(data_or_path, (str, Path)):
        data_path = Path(data_or_path)
        if not data_path.exists():
            raise FileNotFoundError(f"Dataset file not found: {data_path}")
        with open(data_path, 'r', encoding='utf-8') as f:
            dataset = json.load(f)
    elif isinstance(data_or_path, dict):
        dataset = data_or_path
    else:
        raise ValueError("data_or_path must be a file path or dict")

    # 2. Validate
    if not skip_validation:
        is_valid, errors, warnings = validate_dataset(dataset)
        if not is_valid:
            error_msg = "\n".join([f"  - {e}" for e in errors])
            raise ValueError(f"Dataset validation failed against SOP V3.0:\n{error_msg}")
        if warnings:
            print(f"⚠️  {len(warnings)} validation warnings during build:")
            for w in warnings[:5]:
                print(f"  - {w}")
            if len(warnings) > 5:
                print(f"  ... and {len(warnings) - 5} more.")

    # 3. Read Template
    tpl_path = Path(template_path) if template_path else DEFAULT_TEMPLATE_PATH
    if not tpl_path.exists():
        raise FileNotFoundError(f"Template HTML not found at: {tpl_path}")

    with open(tpl_path, 'r', encoding='utf-8') as f:
        template_content = f.read()

    # 4. Inject Dataset
    # We serialize with ensure_ascii=False and indent=2
    json_str = json.dumps(dataset, ensure_ascii=False, indent=2)

    # In template, replace the placeholder with pure JSON for application/json script tag
    placeholder = '/* __STORY_DATA_PLACEHOLDER__ */'
    if placeholder in template_content:
        injected_content = template_content.replace(
            placeholder,
            f"\n{json_str}\n"
        )
    else:
        # Fallback injection before </head> or </body>
        injected_content = template_content.replace(
            '</head>',
            f'<script id="story-data" type="application/json">\n{json_str}\n</script>\n</head>'
        )

    # 5. Update HTML Title
    title = dataset.get('title', '多轨交叉时间轴')
    injected_content = injected_content.replace(
        '<title id="page-title">多轨交叉时间轴与叙事拓扑图鉴</title>',
        f'<title id="page-title">{title} | 竖向多轨交叉时间轴与叙事图鉴</title>'
    )

    # 6. Write Output File
    out_path = Path(output_path).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(injected_content)

    print(f"🎉 Build SUCCESS!")
    print(f"   Output File: {out_path}")
    print(f"   File Size:   {out_path.stat().st_size:,} bytes")
    print(f"   Narrative:   {len(dataset.get('nodes', []))} nodes | {len(dataset.get('tracks', []))} tracks | {len(dataset.get('characters', {}))} characters")
    return out_path

def main():
    parser = argparse.ArgumentParser(description="Compile story timeline dataset into a standalone HTML application.")
    parser.add_argument('--data', '-d', required=True, help="Path to input story dataset JSON file.")
    parser.add_argument('--output', '-o', required=True, help="Path to output HTML file.")
    parser.add_argument('--template', '-t', default=None, help="Optional path to custom template.html.")
    parser.add_argument('--skip-validation', action='store_true', help="Skip SOP V3.0 schema validation.")

    args = parser.parse_args()

    try:
        build_timeline_html(args.data, args.output, args.template, args.skip_validation)
    except Exception as e:
        print(f"❌ Build failed: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
