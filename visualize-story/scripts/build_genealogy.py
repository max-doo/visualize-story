#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genealogy Workbench Builder (V3.2)

Injects a narrative genealogy dataset into the self-contained HTML template.
If ``genealogy.layout`` is missing, the offline compiler is invoked first.
"""

import argparse
import copy
import html
import json
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_TEMPLATE_PATH = SCRIPT_DIR.parent / "assets" / "genealogy_template.html"
DATA_PLACEHOLDER = "/* __GENEALOGY_DATA_PLACEHOLDER__ */"
TEMPLATE_TITLE = "<title>人物谱系图</title>"
RESOURCE_REF_PATTERN = re.compile(
    r"""(?ix)
    (?:src|href)\s*=\s*["']?https?://
    | (?:src|href)\s*=\s*["']?//
    | @import\s+(?:url\()?\s*["']?https?://
    | url\(\s*["']?https?://
    | url\(\s*["']?//
    """
)


def sanitize_story_name(name):
    """Convert a story title or id into a stable file-system slug."""
    if not name:
        return "story"
    clean = re.sub(r"[《》【】\[\]（）()：:·\s]+", "_", str(name))
    clean = re.sub(r"[^a-zA-Z0-9_\u4e00-\u9fa5]+", "", clean).strip("_")
    return clean or "story"


def load_dataset(data_or_path):
    if isinstance(data_or_path, dict):
        dataset = copy.deepcopy(data_or_path)
        data_path = None
    elif not isinstance(data_or_path, (str, Path)):
        raise ValueError("data_or_path must be a JSON file path or a dict")
    else:
        data_path = Path(data_or_path).resolve()
        if not data_path.exists():
            raise FileNotFoundError(f"Dataset file not found: {data_path}")
        with open(data_path, "r", encoding="utf-8") as handle:
            dataset = json.load(handle)
        if not isinstance(dataset, dict):
            raise ValueError(f"Dataset root must be an object: {data_path}")

    if str(SCRIPT_DIR) not in sys.path:
        sys.path.insert(0, str(SCRIPT_DIR))
    from data_hydrator import hydrate_and_normalize_characters
    dataset = hydrate_and_normalize_characters(dataset)
    return dataset, data_path


def derive_slug(dataset, data_path=None, output_path=None):
    """Resolve the story slug following the existing storyline output rules."""
    data_path = Path(data_path) if data_path else None
    if output_path:
        out = Path(output_path)
        if out.name.endswith("_genealogy.html"):
            return sanitize_story_name(out.name[: -len("_genealogy.html")])
        if not out.suffix and out.name not in ("storylines", ".", ""):
            return sanitize_story_name(out.name)
    if data_path and data_path.parent.name not in (
        "storylines",
        ".",
        "",
        "assets",
        "test_outputs",
        "scratch",
        "visual_reports",
    ):
        return sanitize_story_name(data_path.parent.name)
    return sanitize_story_name(dataset.get("id") or dataset.get("title") or "story")


def resolve_output_path(dataset, data_path=None, output_path=None):
    slug = derive_slug(dataset, data_path, output_path)
    if output_path is None:
        final_path = Path("storylines") / slug / f"{slug}_genealogy.html"
    else:
        out = Path(output_path)
        if out.is_dir() or not out.suffix:
            if out.name == "storylines":
                final_path = out / slug / f"{slug}_genealogy.html"
            else:
                final_path = out / f"{slug}_genealogy.html"
        elif out.name in ("genealogy.html", "_genealogy.html"):
            final_path = out.parent / f"{slug}_genealogy.html"
        else:
            final_path = out
    return final_path.resolve(), slug


def ensure_layout(dataset):
    """Return a compiled layout, invoking genealogy_compiler when necessary."""
    genealogy = dataset.get("genealogy")
    if not isinstance(genealogy, dict):
        genealogy = {}
        dataset["genealogy"] = genealogy

    layout = genealogy.get("layout")
    if isinstance(layout, dict) and layout.get("nodes"):
        return layout

    if str(SCRIPT_DIR) not in sys.path:
        sys.path.insert(0, str(SCRIPT_DIR))
    try:
        from genealogy_compiler import compile_genealogy
    except ImportError as exc:
        raise RuntimeError(
            "genealogy.layout is missing and the offline compiler could not be imported. "
            "Expected visualize-story/scripts/genealogy_compiler.py with compile_genealogy()."
        ) from exc

    try:
        result = compile_genealogy(dataset)
    except TypeError:
        result = compile_genealogy(genealogy)

    compiled = None
    if isinstance(result, dict):
        if isinstance(result.get("layout"), dict):
            compiled = result["layout"]
        elif result.get("nodes"):
            compiled = result
        elif isinstance(result.get("genealogy"), dict):
            compiled = result["genealogy"].get("layout")
    if compiled is None:
        compiled = genealogy.get("layout")
    if not isinstance(compiled, dict) or not compiled.get("nodes"):
        raise RuntimeError(
            "genealogy_compiler.compile_genealogy() did not return a usable layout "
            "with a non-empty nodes map."
        )
    genealogy["layout"] = compiled
    return compiled


def build_payload(dataset, layout):
    story_keys = (
        "id",
        "title",
        "subtitle",
        "author",
        "description",
        "topologyType",
        "defaultChronology",
        "background",
        "trackLabels",
    )
    story = {key: dataset[key] for key in story_keys if key in dataset}
    genealogy = dataset.get("genealogy") or {}
    genealogy_public = {key: value for key, value in genealogy.items() if key != "layout"}
    return {
        "story": story,
        "characters": dataset.get("characters") or {},
        "genealogy": genealogy_public,
        "layout": layout,
    }


def resolve_storyline_url(dataset, out_path, slug, explicit_url=None):
    """Resolve a relative link back to the sibling storyline workbench."""
    if isinstance(explicit_url, str) and explicit_url.strip():
        return explicit_url.strip()
    genealogy = dataset.get("genealogy") or {}
    explicit = genealogy.get("storylineUrl")
    if isinstance(explicit, str) and explicit.strip():
        return explicit.strip()
    parent_dir = out_path.parent
    if parent_dir.name.startswith(".build-staging-"):
        parent_dir = parent_dir.parent
    sibling = parent_dir / f"{slug}_storyline.html"
    if sibling.exists():
        return sibling.name
    return f"{slug}_storyline.html"


def inject_dataset(template_text, payload):
    if DATA_PLACEHOLDER not in template_text:
        raise RuntimeError(f"Template is missing the data placeholder: {DATA_PLACEHOLDER}")
    serialized = json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
    serialized = serialized.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    return template_text.replace(DATA_PLACEHOLDER, f"window.GENEALOGY_DATA = {serialized};")


def replace_title(template_text, title, suffix=None):
    safe_title = html.escape(title or "人物谱系图")
    safe_suffix = html.escape(suffix or "家族谱系与宿命因缘")
    page_title = f"{safe_title} · {safe_suffix}"
    if TEMPLATE_TITLE in template_text:
        return template_text.replace(TEMPLATE_TITLE, f"<title>{page_title}</title>", 1)
    return re.sub(r"<title[^>]*>.*?</title>", f"<title>{page_title}</title>", template_text, count=1, flags=re.S)


def self_check(output_text, out_path):
    problems = []
    match = RESOURCE_REF_PATTERN.search(output_text)
    if match:
        problems.append(f"external resource reference detected: {match.group(0)!r}")
    if "__GENEALOGY_DATA_PLACEHOLDER__" in output_text:
        problems.append("data placeholder was not replaced")
    if "__JS_BODY__" in output_text:
        problems.append("template build marker was not replaced")
    # Typography Compliance Check (Strict Floor: 12px)
    typo_violations = (
        re.findall(r'text-\[(?:[0-9]|1[0-1])(?:\.[0-9]+)?px\]', output_text) +
        re.findall(r'font-size\s*:\s*(?:[0-9]|1[0-1])(?:\.[0-9]+)?px\b', output_text) +
        re.findall(r'font-size\s*:\s*calc\((?:[0-9]|1[0-1])(?:\.[0-9]+)?px\s*\*', output_text) +
        re.findall(r'font-size=[\"\'](?:[0-9]|1[0-1])[\"\']', output_text)
    )
    if typo_violations:
        problems.append(
            f"typography compliance check failed (floor 12px): {len(typo_violations)} violation(s), e.g. {typo_violations[:5]}"
        )
    if problems:
        raise RuntimeError(f"Build self-check failed for {out_path}:\n  - " + "\n  - ".join(problems))


def update_dashboard_if_needed(out_path):
    storylines_root = None
    for parent in (out_path.parent, out_path.parent.parent):
        if parent.name.lower() == "storylines":
            storylines_root = parent
            break
    if storylines_root is None or not storylines_root.exists():
        return
    if str(SCRIPT_DIR) not in sys.path:
        sys.path.insert(0, str(SCRIPT_DIR))
    try:
        from build_dashboard import update_dashboard
        update_dashboard(storylines_root)
    except Exception as exc:  # dashboard refresh must never break the build
        print(f"[WARN] Could not auto-update dashboard: {exc}", file=sys.stderr)


def build_genealogy_html(
    data_or_path,
    output_path=None,
    template_path=None,
    update_dashboard_flag=True,
    storyline_url=None,
    quiet=False,
):
    """Build a standalone genealogy HTML workbench and return its path."""
    dataset, data_path = load_dataset(data_or_path)
    layout = ensure_layout(dataset)
    out_path, slug = resolve_output_path(dataset, data_path, output_path)

    tpl_path = Path(template_path).resolve() if template_path else DEFAULT_TEMPLATE_PATH
    if not tpl_path.exists():
        raise FileNotFoundError(f"Template HTML not found: {tpl_path}")
    template_text = tpl_path.read_text(encoding="utf-8")
    template_text = template_text.replace("\r\n", "\n").replace("\r", "\n")

    payload = build_payload(dataset, layout)
    resolved_storyline_url = resolve_storyline_url(dataset, out_path, slug, storyline_url)
    if resolved_storyline_url:
        payload["story"]["storylineUrl"] = resolved_storyline_url
    output_text = inject_dataset(template_text, payload)
    title = dataset.get("title") or (payload.get("story") or {}).get("title") or "人物谱系图"
    genealogy = dataset.get("genealogy") or {}
    ui_labels = genealogy.get("uiLabels") or {}
    default_suffix = (
        "人物关系与命运网络"
        if (genealogy.get("mode") or "kinship") == "network"
        else "家族谱系与宿命因缘"
    )
    output_text = replace_title(
        output_text,
        title,
        ui_labels.get("documentTitleSuffix") or default_suffix,
    )
    output_text = output_text.replace('<main class="viewport" id="viewport"',
                                      f'<main class="viewport" id="viewport" data-story="{html.escape(slug)}"', 1)

    self_check(output_text, out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(output_text)

    nodes = layout.get("nodes") or {}
    unions = layout.get("unions") or {}
    meta = layout.get("metanarrativeEdges") or {}
    twins = layout.get("twinLinks") or {}
    sizes = out_path.stat().st_size
    if not quiet:
        print("Build SUCCESS!")
        print(f"   Output File: {out_path}")
        print(f"   File Size:   {sizes:,} bytes ({sizes / 1024:.1f} KB)")
        print(
            f"   Genealogy:   {len(nodes)} nodes | {len(unions)} unions | "
            f"{len(meta)} fate links | {len(twins)} twin links"
        )
        print("   Self-check:  no remote resources, no placeholder residue")

    if update_dashboard_flag:
        update_dashboard_if_needed(out_path)

    return out_path


def main():
    parser = argparse.ArgumentParser(
        description="Build a zero-dependency narrative genealogy HTML workbench (V3.2)."
    )
    parser.add_argument("--data", "-d", required=True, help="Path to the story dataset JSON.")
    parser.add_argument(
        "--output",
        "-o",
        default=None,
        help="Output file or directory (default: storylines/<slug>/<slug>_genealogy.html).",
    )
    parser.add_argument("--template", "-t", default=None, help="Optional custom template path.")
    parser.add_argument(
        "--no-dashboard",
        action="store_true",
        help="Skip refreshing storylines/index.html.",
    )
    parser.add_argument(
        "--storyline-url",
        default=None,
        help="Override the relative link back to the sibling storyline workbench.",
    )
    args = parser.parse_args()
    try:
        build_genealogy_html(
            args.data,
            output_path=args.output,
            template_path=args.template,
            update_dashboard_flag=not args.no_dashboard,
            storyline_url=args.storyline_url,
        )
    except Exception as exc:
        print(f"Build failed: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
