#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Unified Character Dossier & Relationship Hydrator (V3.3)
Part of the VisualizeStory core pipeline.

Ensures 100% data consistency between Storyline (template.html) and
Genealogy (genealogy_template.html) character cards.

Key functionalities:
1. Unions SSOT Projection: If genealogy.unions exists, it acts as the Single Source
   of Truth to automatically calculate parents, partners, children, and siblings,
   projecting them deterministically into characters[id].relations.
2. Field Alias Normalization: Merges and aligns field aliases across namespaces:
   - Totem / Symbol: totemSymbol <-> totem <-> symbol
   - Quote: signatureQuote <-> quote
   - Fate / Lifespan: epitaph <-> lifespan <-> arc
   - Generation badge: infers characters[id].faction from characterOverrides.generation
     if faction is missing.
"""

import copy
import json
import sys
from pathlib import Path


def hydrate_and_normalize_characters(dataset: dict) -> dict:
    """
    Hydrate and normalize character dossiers and relationships in the given dataset.
    Operates safely in-place on the dataset dict and returns it.
    """
    if not isinstance(dataset, dict):
        return dataset

    characters = dataset.setdefault("characters", {})
    if not isinstance(characters, dict):
        return dataset

    genealogy = dataset.get("genealogy")
    if not isinstance(genealogy, dict):
        genealogy = {}

    overrides = genealogy.get("characterOverrides", {})
    if not isinstance(overrides, dict):
        overrides = {}

    unions = genealogy.get("unions", {})

    # 1. Relationship SSOT Projection: Derive characters[id].relations from unions
    if isinstance(unions, dict) and unions:
        unions_by_spouse = {}
        unions_by_child = {}

        for u in unions.values():
            if not isinstance(u, dict):
                continue
            raw_spouses = u.get("spouses") or []
            if not isinstance(raw_spouses, (list, tuple, set)):
                raw_spouses = [raw_spouses] if raw_spouses else []
            u_spouses = [str(s).strip() for s in raw_spouses if s and str(s).strip()]

            raw_children = u.get("children") or []
            if not isinstance(raw_children, (list, tuple, set)):
                raw_children = [raw_children] if raw_children else []
            u_children = [str(c).strip() for c in raw_children if c and str(c).strip()]

            entry = {"spouses": u_spouses, "children": u_children, "raw": u}
            for s in u_spouses:
                unions_by_spouse.setdefault(s, []).append(entry)
            for c in u_children:
                unions_by_child.setdefault(c, []).append(entry)

        for char_id, char_data in characters.items():
            if not isinstance(char_data, dict):
                continue

            parents = set()
            spouses = set()
            children = set()
            siblings = set()

            # Inspect unions where this character is registered as a child
            for u_entry in unions_by_child.get(char_id, []):
                for s in u_entry["spouses"]:
                    if s != char_id:
                        parents.add(s)
                for c in u_entry["children"]:
                    if c != char_id:
                        siblings.add(c)

            # Inspect unions where this character is registered as a spouse / partner
            for u_entry in unions_by_spouse.get(char_id, []):
                for s in u_entry["spouses"]:
                    if s != char_id:
                        spouses.add(s)
                for c in u_entry["children"]:
                    if c != char_id:
                        children.add(c)

            # Preserve other relations that aren't parents/spouses/children/siblings
            existing_relations = char_data.get("relations")
            existing_others = []
            if isinstance(existing_relations, dict):
                raw_others = existing_relations.get("others", [])
                if isinstance(raw_others, list):
                    existing_others = raw_others
                elif isinstance(raw_others, (str, int)):
                    existing_others = [str(raw_others)]
            elif isinstance(existing_relations, list):
                existing_others = existing_relations

            known_relatives = parents | spouses | children | siblings
            filtered_others = []
            for item in existing_others:
                if not item:
                    continue
                s_item = str(item).strip()
                if s_item and s_item not in known_relatives and s_item != char_id:
                    filtered_others.append(s_item)

            char_data["relations"] = {
                "parents": sorted(list(parents)),
                "partners": sorted(list(spouses)),
                "children": sorted(list(children)),
                "siblings": sorted(list(siblings)),
                "others": sorted(list(dict.fromkeys(filtered_others))),
            }

    # 2. Field Normalization & Merging: Eliminate naming discrepancies
    for char_id, char_data in characters.items():
        if not isinstance(char_data, dict):
            continue

        cov = overrides.get(char_id, {})
        if not isinstance(cov, dict):
            cov = {}

        # 2.1 Totem / Symbol unification
        totem = (
            cov.get("totemSymbol")
            or char_data.get("totem")
            or char_data.get("symbol")
            or char_data.get("totemSymbol")
            or ""
        )
        if isinstance(totem, str):
            totem = totem.strip()
        else:
            totem = str(totem)
        char_data["totem"] = totem
        char_data["symbol"] = totem
        char_data["totemSymbol"] = totem

        # 2.2 Signature quote unification
        quote = (
            cov.get("signatureQuote")
            or char_data.get("quote")
            or char_data.get("signatureQuote")
            or ""
        )
        if isinstance(quote, str):
            quote = quote.strip()
        else:
            quote = str(quote)
        char_data["quote"] = quote
        char_data["signatureQuote"] = quote

        # 2.3 Epitaph / Fate / Lifespan unification
        epitaph = (
            cov.get("epitaph")
            or char_data.get("lifespan")
            or char_data.get("arc")
            or char_data.get("epitaph")
            or ""
        )
        if isinstance(epitaph, str):
            epitaph = epitaph.strip()
        else:
            epitaph = str(epitaph)
        char_data["lifespan"] = epitaph
        char_data["arc"] = epitaph
        char_data["epitaph"] = epitaph

        # 2.4 Faction / Generation badge enrichment
        if "generation" in cov and not char_data.get("faction"):
            gen_idx = cov["generation"]
            if isinstance(gen_idx, int) and not isinstance(gen_idx, bool):
                char_data["faction"] = f"第 {gen_idx} 代" if gen_idx > 0 else "序代 / 超验"
            elif gen_idx is not None:
                char_data["faction"] = str(gen_idx)

        # 2.5 Bio fallback hygiene
        if not char_data.get("bio") and cov.get("bio"):
            char_data["bio"] = str(cov["bio"]).strip()

    return dataset


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="Hydrate and normalize character dossiers and relationships (V3.3)."
    )
    parser.add_argument("--data", "-d", required=True, help="Path to story dataset JSON.")
    parser.add_argument(
        "--inplace", "-i", action="store_true", help="Write changes directly back to the file."
    )
    args = parser.parse_args()

    data_path = Path(args.data).resolve()
    if not data_path.exists():
        print(f"Error: dataset file not found at {data_path}", file=sys.stderr)
        sys.exit(1)

    with open(data_path, "r", encoding="utf-8") as f:
        dataset = json.load(f)

    hydrated = hydrate_and_normalize_characters(dataset)

    if args.inplace:
        with open(data_path, "w", encoding="utf-8") as f:
            json.dump(hydrated, f, ensure_ascii=False, indent=2)
        print(f"Successfully hydrated and wrote back to {data_path}")
    else:
        print(json.dumps(hydrated.get("characters"), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
