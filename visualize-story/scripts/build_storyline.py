#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Storyline Compiler / Builder (SOP V3.1)
Injects validated story dataset into the HTML interactive template to produce
a production-grade, 100% self-contained standalone HTML visualization application
with Chapter Companion, Panoptic Book Dossier, and Dramatic Analytics.

Enforces unified output directory standard:
  storylines/<storyname>/<storyname>_storyline.html
and automatically synchronizes the root dashboard:
  storylines/index.html
"""

import re
import sys
import json
import argparse
from pathlib import Path
from validate_storyline import validate_dataset
from background_presets import (
    DEFAULT_BACKGROUND_PRESET,
    VALID_BACKGROUND_PRESETS,
    resolve_background_preset,
    runtime_preset_payload,
)

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_TEMPLATE_PATH = SCRIPT_DIR.parent / 'assets' / 'template.html'
OFFLINE_TAILWIND_PATH = SCRIPT_DIR.parent / 'assets' / 'tailwind.offline.css'

TRACK_ICON_KEYS = {
    '🏛️': 'landmark', '🏛': 'landmark',
    '📜': 'scroll',
    '⚔️': 'sword', '⚔': 'sword',
    '🌹': 'flame',
    '🛡️': 'shield', '🛡': 'shield',
    '👁️': 'eye', '👁': 'eye',
    '🚀': 'rocket',
    '🌌': 'galaxy',
    '⛏️': 'pickaxe', '⛏': 'pickaxe',
    '🕊️': 'dove', '🕊': 'dove',
    '🍂': 'leaf',
    '🩸': 'blood',
    '🔍': 'search',
}

EMOJI_PATTERN = re.compile(
    '[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uE000-\uF8FF]\uFE0F?'
)


def strip_decorative_symbols(value):
    """Remove emoji and decorative arrow glyphs from strings recursively."""
    if isinstance(value, str):
        cleaned = re.sub(r'\s*[\u2190-\u21FF\u2794-\u27BF]+\s*', ' -> ', value)
        cleaned = EMOJI_PATTERN.sub('', cleaned)
        return re.sub(r'\s{2,}', ' ', cleaned).strip()
    if isinstance(value, list):
        return [strip_decorative_symbols(item) for item in value]
    if isinstance(value, dict):
        return {key: strip_decorative_symbols(item) for key, item in value.items()}
    return value


def normalize_story_dataset(dataset):
    """Normalize decorative icon fields before injecting data into the template."""
    if not isinstance(dataset, dict):
        return dataset

    for track in dataset.get('tracks', []):
        if isinstance(track, dict):
            icon = str(track.get('icon') or '').strip()
            if icon in TRACK_ICON_KEYS:
                track['icon'] = TRACK_ICON_KEYS[icon]

    return strip_decorative_symbols(dataset)

def sanitize_story_name(name):
    """Sanitizes story name for file and folder naming."""
    if not name:
        return "story"
    # Remove 《》, brackets, special punctuation
    clean = re.sub(r'[《》【】\[\]（）()：:·\s]+', '_', name)
    clean = re.sub(r'[^a-zA-Z0-9_\u4e00-\u9fa5]+', '', clean).strip('_')
    return clean or "story"

def resolve_output_path(data_or_path, dataset, output_path=None, story_name=None):
    """
    Resolves the canonical output path conforming to:
    storylines/<storyname>/<storyname>_storyline.html
    """
    # 1. Determine story_name
    if not story_name:
        if output_path:
            p_out = Path(output_path)
            if p_out.name.endswith('_storyline.html'):
                story_name = p_out.name[:-len('_storyline.html')]
            elif not p_out.suffix and p_out.name not in ('storylines', '.', ''):
                story_name = p_out.name
        
        if not story_name and isinstance(data_or_path, (str, Path)):
            p_data = Path(data_or_path)
            parent_name = p_data.parent.name
            if parent_name not in ('storylines', '.', '', 'assets', 'test_outputs'):
                story_name = parent_name

        if not story_name:
            if dataset.get('id'):
                story_name = dataset['id']
            elif dataset.get('title'):
                story_name = sanitize_story_name(dataset['title'])
            else:
                story_name = "story"

    story_name = sanitize_story_name(story_name)

    # 2. Determine final output Path
    if output_path is None:
        final_path = Path("storylines") / story_name / f"{story_name}_storyline.html"
    else:
        p = Path(output_path)
        if p.is_dir() or not p.suffix:
            # Output is a directory
            if p.name == "storylines":
                final_path = p / story_name / f"{story_name}_storyline.html"
            else:
                final_path = p / f"{story_name}_storyline.html"
        else:
            # Output is a filename
            if p.name == "storyline.html":
                # Convert generic name to <storyname>_storyline.html
                final_path = p.parent / f"{story_name}_storyline.html"
            else:
                final_path = p

    return final_path.resolve(), story_name

def build_storyline_html(
    data_or_path,
    output_path=None,
    template_path=None,
    skip_validation=False,
    story_name=None,
    update_dashboard_flag=True,
    strict=False,
    background_preset=None,
    link_genealogy=False,
    quiet=False,
):
    """
    Compiles dataset into standalone HTML file conforming to SOP V3.1.
    """
    # 1. Load Data
    data_file_path = None
    if isinstance(data_or_path, (str, Path)):
        data_file_path = Path(data_or_path).resolve()
        if not data_file_path.exists():
            raise FileNotFoundError(f"Dataset file not found: {data_file_path}")
        with open(data_file_path, 'r', encoding='utf-8') as f:
            dataset = json.load(f)
    elif isinstance(data_or_path, dict):
        dataset = data_or_path
    else:
        raise ValueError("data_or_path must be a file path or dict")

    # Hydrate characters & relations (SOP V3.3 SSOT)
    if str(SCRIPT_DIR) not in sys.path:
        sys.path.insert(0, str(SCRIPT_DIR))
    from data_hydrator import hydrate_and_normalize_characters
    dataset = hydrate_and_normalize_characters(dataset)

    dataset = normalize_story_dataset(dataset)
    if background_preset:
        dataset['background'] = {'preset': background_preset}

    # 2. Validate
    if not skip_validation:
        is_valid, errors, warnings = validate_dataset(dataset, strict=strict)
        if not is_valid:
            error_msg = "\n".join([f"  - {e}" for e in errors])
            raise ValueError(f"Dataset validation failed against SOP V3.1:\n{error_msg}")
        if warnings:
            print(f"[WARN] {len(warnings)} validation warnings during build:")
            for w in warnings[:5]:
                print(f"  - {w}")
            if len(warnings) > 5:
                print(f"  ... and {len(warnings) - 5} more.")

    # 3. Resolve Output Path (<storyname>_storyline.html)
    out_path, story_slug = resolve_output_path(data_file_path, dataset, output_path, story_name)

    # 4. Read Template
    tpl_path = Path(template_path) if template_path else DEFAULT_TEMPLATE_PATH
    if not tpl_path.exists():
        raise FileNotFoundError(f"Template HTML not found at: {tpl_path}")

    with open(tpl_path, 'r', encoding='utf-8', newline='') as f:
        template_content = f.read()
    template_content = template_content.replace('\r\n', '\u000a').replace('\r', '\u000a')

    tailwind_css = OFFLINE_TAILWIND_PATH.read_text(encoding='utf-8')
    tailwind_css = re.sub(r'/\*! tailwindcss[^*]*\*/', '', tailwind_css, count=1)
    css_placeholder = '/* __TAILWIND_CSS__ */'
    if css_placeholder not in template_content:
        raise ValueError('Template is missing the offline Tailwind CSS placeholder')
    template_content = template_content.replace(css_placeholder, tailwind_css, 1)

    # 5. Inject Background Presets
    presets_json = json.dumps(runtime_preset_payload(), ensure_ascii=False, indent=2)
    presets_placeholder = '/* __BACKGROUND_PRESETS_PLACEHOLDER__ */'
    if presets_placeholder in template_content:
        template_content = template_content.replace(presets_placeholder, f"\n{presets_json}\n")
    else:
        template_content = template_content.replace(
            '</head>',
            f'<script id="background-presets" type="application/json">\n{presets_json}\n</script>\n</head>'
        )

    # 6. Inject Dataset
    genealogy_link = None
    genealogy_ns = dataset.get("genealogy") if isinstance(dataset.get("genealogy"), dict) else {}
    explicit_genealogy = genealogy_ns.get("workbenchUrl")
    if isinstance(explicit_genealogy, str) and explicit_genealogy.strip():
        genealogy_link = explicit_genealogy.strip()
    else:
        sibling = out_path.parent / f"{story_slug}_genealogy.html"
        if sibling.exists() or link_genealogy:
            genealogy_link = sibling.name
    if genealogy_link:
        dataset["genealogyWorkbench"] = genealogy_link

    json_str = json.dumps(dataset, ensure_ascii=False, indent=2)

    placeholder = '/* __STORY_DATA_PLACEHOLDER__ */'
    if placeholder in template_content:
        injected_content = template_content.replace(
            placeholder,
            f"\n{json_str}\n"
        )
    else:
        injected_content = template_content.replace(
            '</head>',
            f'<script id="story-data" type="application/json">\n{json_str}\n</script>\n</head>'
        )

    # 7. Update HTML Title
    title = dataset.get('title', '多轨交叉故事线')
    injected_content = injected_content.replace(
        '<title id="page-title">多轨交叉时间轴与叙事拓扑图鉴</title>',
        f'<title id="page-title">{title} | 竖向多轨交叉故事线与叙事图鉴</title>'
    ).replace(
        '<title id="page-title">多轨交叉故事线与叙事拓扑图鉴</title>',
        f'<title id="page-title">{title} | 竖向多轨交叉故事线与叙事图鉴</title>'
    )

    remote_resource = re.search(
        r'<(?:script|link|img)\b[^>]*(?:src|href)\s*=\s*["\']https?://',
        injected_content,
        flags=re.IGNORECASE,
    )
    if remote_resource:
        raise ValueError('Built storyline still references a remote runtime resource')

    # Typography Compliance Check (Strict Floor: 12px)
    typo_violations = (
        re.findall(r'text-\[(?:[0-9]|1[0-1])(?:\.[0-9]+)?px\]', injected_content) +
        re.findall(r'font-size\s*:\s*(?:[0-9]|1[0-1])(?:\.[0-9]+)?px\b', injected_content) +
        re.findall(r'font-size\s*:\s*calc\((?:[0-9]|1[0-1])(?:\.[0-9]+)?px\s*\*', injected_content) +
        re.findall(r'font-size=[\"\'](?:[0-9]|1[0-1])[\"\']', injected_content)
    )
    if typo_violations:
        raise ValueError(
            f"Built storyline failed typography compliance check (floor 12px):\n"
            f"  Found {len(typo_violations)} violation(s): {typo_violations[:5]}"
        )

    # 8. Write Output File
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(injected_content)

    narr_info = f"{len(dataset.get('nodes', []))} nodes | {len(dataset.get('tracks', []))} tracks | {len(dataset.get('characters', {}))} characters"
    if dataset.get('chapters'):
        narr_info += f" | {len(dataset['chapters'])} chapters"
    if dataset.get('bookDossier'):
        narr_info += " | DIMENSION-5 Dossier"
    preset_key = resolve_background_preset(dataset)
    if not quiet:
        print("Build SUCCESS!")
        print(f"   Output File: {out_path}")
        print(f"   File Size:   {out_path.stat().st_size:,} bytes")
        print(f"   Background:  {preset_key}")
        print(f"   Narrative:   {narr_info}")

    # 9. Synchronize Dashboard if output is inside storylines/
    if update_dashboard_flag:
        storylines_root = None
        for parent in [out_path.parent, out_path.parent.parent]:
            if parent.name.lower() == 'storylines':
                storylines_root = parent
                break
        if not storylines_root:
            if Path("storylines").exists():
                storylines_root = Path("storylines").resolve()

        if storylines_root and storylines_root.exists():
            try:
                from build_dashboard import update_dashboard
                update_dashboard(storylines_root)
            except Exception as d_err:
                print(f"[WARN] Could not auto-update dashboard: {d_err}", file=sys.stderr)

    return out_path

def main():
    parser = argparse.ArgumentParser(description="Compile story storyline dataset into a standalone HTML application (SOP V3.1).")
    parser.add_argument('--data', '-d', required=True, help="Path to input story dataset JSON file.")
    parser.add_argument('--output', '-o', default=None, help="Path to output HTML file or directory (default: storylines/<storyname>/<storyname>_storyline.html).")
    parser.add_argument('--story-name', default=None, help="Story prefix name for <storyname>_storyline.html.")
    parser.add_argument('--template', '-t', default=None, help="Optional path to custom template.html.")
    parser.add_argument('--skip-validation', action='store_true', help="Skip SOP V3.1 schema validation.")
    parser.add_argument('--no-dashboard', action='store_true', help="Skip auto-updating storylines/index.html dashboard.")
    parser.add_argument(
        '--background',
        choices=VALID_BACKGROUND_PRESETS,
        default=None,
        help=f"Override the story background preset (default from dataset: {DEFAULT_BACKGROUND_PRESET}).",
    )

    args = parser.parse_args()

    try:
        build_storyline_html(
            args.data,
            output_path=args.output,
            template_path=args.template,
            skip_validation=args.skip_validation,
            story_name=args.story_name,
            update_dashboard_flag=not args.no_dashboard,
            background_preset=args.background,
        )
    except Exception as e:
        print(f"Build failed: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
