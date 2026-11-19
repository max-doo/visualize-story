#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Strict validator for the V3.2 genealogy namespace.

Validates the literary/data contract first, then delegates geometric
invariants to genealogy_compiler.verify_layout when a compiled layout exists.
"""

import json
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")


NATURES = {
    "formal_marriage",
    "illicit_liaison",
    "incestuous_passion",
    "spiritual_pact",
    "adoptive",
}

TONES = {
    "alliance",
    "conflict",
    "influence",
    "neutral",
    "ambivalent",
}

LAYOUT_MODES = {
    "ranked",
    "clustered",
    "radial",
}

TRACKS = {
    "aureliano",
    "arcadio",
    "matriarch",
    "outsider",
    "prophet",
    "destiny_climax",
}

METATYPES = {
    "curse_ouroboros_loop",
    "prophecy_oracle",
    "fatal_duel_ghost",
}

CREDIBILITY = {"canonical", "disputed", "alleged"}


def _display_width(value):
    width = 0
    for ch in str(value or ""):
        width += 2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1
    return width


def _is_pos_number(value):
    return isinstance(value, (int, float)) and value == value and value > 0


def _check_cycle(child_to_parents):
    """Return one cycle path when the biological parent graph is cyclic."""
    state = {}
    stack = []

    def visit(node):
        state[node] = 1
        stack.append(node)
        for parent in child_to_parents.get(node, ()):  # child -> parents
            if state.get(parent) == 1:
                idx = stack.index(parent)
                return stack[idx:] + [parent]
            if state.get(parent, 0) == 0:
                found = visit(parent)
                if found:
                    return found
        stack.pop()
        state[node] = 2
        return None

    for node in list(child_to_parents):
        if state.get(node, 0) == 0:
            found = visit(node)
            if found:
                return found
    return None


def validate_genealogy_dataset(dataset, strict=False):
    """Validate a full story dataset. Returns (is_valid, errors, warnings)."""
    errors = []
    warnings = []

    if not isinstance(dataset, dict):
        return False, ["Dataset root must be a JSON object."], []
    chars = dataset.get("characters")
    if not isinstance(chars, dict) or not chars:
        return False, ["Dataset must contain a non-empty characters object."], []
    genealogy = dataset.get("genealogy")
    if not isinstance(genealogy, dict):
        return False, ["Dataset is missing the genealogy namespace."], []

    version = str(genealogy.get("version"))
    if version not in ("3.2", "3.3", "4.0", "4.1"):
        errors.append("genealogy.version must be '3.2', '3.3', '4.0', or '4.1'.")
    is_v4 = version in ("4.0", "4.1")

    layout_mode = genealogy.get("layoutMode")
    if layout_mode is not None:
        if layout_mode not in LAYOUT_MODES:
            errors.append(f"genealogy.layoutMode must be one of {sorted(LAYOUT_MODES)}.")
    else:
        layout_mode = "clustered" if "clusters" in genealogy else ("kinship" if genealogy.get("mode") == "kinship" else "ranked")

    mode = genealogy.get("mode") or ("kinship" if layout_mode == "ranked" else "network")
    if mode not in ("kinship", "network"):
        errors.append("genealogy.mode must be 'kinship' or 'network'.")

    # Clusters validation
    clusters = genealogy.get("clusters")
    cluster_ids = set()
    referenced_characters = set()
    if clusters is not None:
        if not isinstance(clusters, list):
            errors.append("genealogy.clusters must be an array.")
        else:
            for c_idx, cluster in enumerate(clusters):
                if not isinstance(cluster, dict):
                    errors.append(f"genealogy.clusters[{c_idx}] must be an object.")
                    continue
                cid = cluster.get("id")
                if not isinstance(cid, str) or not cid.strip():
                    errors.append(f"genealogy.clusters[{c_idx}] missing non-empty id.")
                elif cid in cluster_ids:
                    errors.append(f"Duplicate cluster id '{cid}'.")
                else:
                    cluster_ids.add(cid)
                if not str(cluster.get("label") or "").strip():
                    errors.append(f"Cluster '{cid or c_idx}' missing label.")
                members = cluster.get("members")
                if not isinstance(members, list):
                    errors.append(f"Cluster '{cid or c_idx}' members must be an array.")
                else:
                    for mem in members:
                        if mem not in chars:
                            errors.append(f"Cluster '{cid}' references unknown character '{mem}'.")
                        else:
                            referenced_characters.add(mem)

    has_generations = isinstance(genealogy.get("generations"), list) and genealogy["generations"]
    has_bands = isinstance(genealogy.get("bands"), list) and genealogy["bands"]
    if has_generations and has_bands:
        gen_idx = {item.get("index") for item in genealogy["generations"] if isinstance(item, dict)}
        band_idx = {item.get("index") for item in genealogy["bands"] if isinstance(item, dict)}
        if gen_idx != band_idx:
            warnings.append(
                "genealogy defines both 'generations' and 'bands' with different indexes; "
                "the compiler ignores 'bands' when 'generations' is present."
            )
    generations = genealogy.get("generations") or genealogy.get("bands")
    gen_indexes = []
    if generations is None and (layout_mode in ("clustered", "radial") or cluster_ids):
        generations = []
    else:
        if not isinstance(generations, list) or not generations:
            errors.append("genealogy.generations/bands must be a non-empty array.")
            generations = []
        for item in generations:
            if not isinstance(item, dict):
                errors.append("Each genealogy.generations entry must be an object.")
                continue
            index = item.get("index")
            if not isinstance(index, int) or index < 0:
                errors.append(f"Invalid generation index: {index!r}.")
                continue
            gen_indexes.append(index)
            if not str(item.get("label") or "").strip():
                warnings.append(f"Generation {index} has an empty label.")
        if gen_indexes:
            expected = list(range(min(gen_indexes), max(gen_indexes) + 1))
            if sorted(set(gen_indexes)) != expected:
                errors.append(f"Generation indexes must be continuous, got {sorted(set(gen_indexes))}.")

    overrides = genealogy.get("characterOverrides")
    if not isinstance(overrides, dict) or not overrides:
        errors.append("genealogy.characterOverrides must be a non-empty object.")
        overrides = {}

    for cid, override in overrides.items():
        if cid not in chars:
            errors.append(f"Override references unknown character id '{cid}'.")
            continue
        if not isinstance(override, dict):
            errors.append(f"Override '{cid}' must be an object.")
            continue
        generation = override.get("generation")
        if generation is not None:
            if not isinstance(generation, int) or generation < 0:
                errors.append(f"Override '{cid}' has invalid generation {generation!r}.")
            elif gen_indexes and generation not in gen_indexes:
                errors.append(f"Override '{cid}' generation {generation} is not declared in generations.")
        elif mode == "kinship" or (layout_mode == "ranked" and not is_v4):
            errors.append(f"Override '{cid}' missing generation.")

        if mode == "kinship" and override.get("gender") not in ("male", "female", "other"):
            errors.append(f"Override '{cid}' has invalid gender.")
        micro = override.get("microParents")
        if mode == "kinship" and (
            not isinstance(micro, dict) or not micro.get("father") or not micro.get("mother")
        ):
            errors.append(f"Override '{cid}' must provide microParents.father and microParents.mother.")
        elif isinstance(micro, dict):
            micro_text = f"父:{micro.get('father')}·母:{micro.get('mother')}"
            if _display_width(micro_text) > 36:
                warnings.append(
                    f"Override '{cid}' microParents is too wide for one line ({_display_width(micro_text)} units)."
                )
        apparent = override.get("apparentTrack")
        soul = override.get("soulTrack")
        if mode == "kinship":
            if apparent not in TRACKS or soul not in TRACKS:
                errors.append(f"Override '{cid}' has invalid apparentTrack/soulTrack.")
        else:
            for key, value in (("apparentTrack", apparent), ("soulTrack", soul)):
                if value is not None and not str(value).strip():
                    errors.append(f"Override '{cid}' has empty {key}.")
        if apparent != soul and "twin" not in str(override.get("twinGroup") or "").lower():
            # Twin duality may be encoded by twinLinks instead of twinGroup.
            pass
        if override.get("flankSide") not in (None, "left", "right", "center"):
            errors.append(f"Override '{cid}' has invalid flankSide.")

        # Cluster affiliations validation
        affiliations = override.get("clusterAffiliations")
        if affiliations is not None:
            if not isinstance(affiliations, list):
                errors.append(f"Override '{cid}' clusterAffiliations must be an array.")
            else:
                for aff in affiliations:
                    if not isinstance(aff, dict):
                        errors.append(f"Override '{cid}' clusterAffiliations item must be an object.")
                    elif cluster_ids and aff.get("clusterId") not in cluster_ids:
                        errors.append(f"Override '{cid}' clusterAffiliations references unknown clusterId '{aff.get('clusterId')}'.")

    unions = genealogy.get("unions")
    if not isinstance(unions, dict) or not unions:
        errors.append("genealogy.unions must be a non-empty object.")
        unions = {}

    child_owner = {}
    child_to_parents = defaultdict(set)
    spouse_pair_seen = {}
    for uid, union in unions.items():
        if not isinstance(union, dict):
            errors.append(f"Union '{uid}' must be an object.")
            continue
        if union.get("id") != uid:
            errors.append(f"Union key '{uid}' does not match union.id {union.get('id')!r}.")

        # Support participants and spouses
        participants = union.get("participants")
        spouses = union.get("spouses")
        members = []
        if participants is not None:
            if not isinstance(participants, list) or len(participants) < 2:
                errors.append(f"Union '{uid}' participants must be an array of at least 2 members.")
            elif len(set(participants)) != len(participants):
                errors.append(f"Union '{uid}' participants cannot contain duplicates.")
            else:
                members = participants
            for mid in (participants or []):
                if mid not in chars:
                    errors.append(f"Union '{uid}' references unknown participant '{mid}'.")
                else:
                    referenced_characters.add(mid)
        elif spouses is not None:
            if not isinstance(spouses, list) or len(spouses) != 2:
                errors.append(f"Union '{uid}' must have exactly two spouses.")
                spouses = []
            elif spouses[0] == spouses[1]:
                errors.append(f"Union '{uid}' cannot pair a character with themself.")
            else:
                members = spouses
            for sid in spouses:
                if sid not in chars:
                    errors.append(f"Union '{uid}' references unknown spouse '{sid}'.")
                else:
                    referenced_characters.add(sid)
        else:
            errors.append(f"Union '{uid}' must provide participants or spouses.")

        # Directed
        directed = union.get("directed")
        if directed is not None:
            if not isinstance(directed, bool):
                errors.append(f"Union '{uid}' directed must be a boolean.")
            if directed:
                source = union.get("source")
                target = union.get("target")
                if not source or source not in chars:
                    errors.append(f"Directed union '{uid}' requires valid source in characters.")
                if not target or target not in chars:
                    errors.append(f"Directed union '{uid}' requires valid target in characters.")

        # Tone
        tone = union.get("tone") or union.get("defaultTone")
        if tone is not None and tone not in TONES:
            errors.append(f"Union '{uid}' has invalid tone '{tone}'. Must be one of {sorted(TONES)}.")

        # Phases
        phases = union.get("phases")
        if phases is not None:
            if not isinstance(phases, list):
                errors.append(f"Union '{uid}' phases must be an array.")
            else:
                for p_idx, phase in enumerate(phases):
                    if not isinstance(phase, dict):
                        errors.append(f"Union '{uid}' phase {p_idx} must be an object.")
                        continue
                    p_tone = phase.get("tone")
                    if p_tone is not None and p_tone not in TONES:
                        errors.append(f"Union '{uid}' phase {p_idx} invalid tone '{p_tone}'.")

        # Nature
        nature = union.get("nature")
        if mode == "kinship" and nature not in NATURES:
            errors.append(f"Union '{uid}' has invalid nature '{nature}'.")
        elif not is_v4 and mode == "network" and not (isinstance(nature, str) and nature.strip()):
            errors.append(f"Union '{uid}' requires a non-empty nature.")
        elif nature is not None and not (isinstance(nature, str) and nature.strip()):
            errors.append(f"Union '{uid}' has invalid nature.")

        generation = union.get("generation")
        if generation is not None:
            if not isinstance(generation, int) or generation < 0:
                errors.append(f"Union '{uid}' has invalid generation {generation!r}.")
        elif layout_mode == "ranked" and mode == "kinship":
            errors.append(f"Union '{uid}' missing generation.")

        if union.get("credibility") not in (None, *CREDIBILITY):
            errors.append(f"Union '{uid}' has invalid credibility.")

        children = union.get("children")
        if children is None and (mode == "network" or layout_mode in ("clustered", "radial") or union.get("isHyperedge")):
            children = []
        if not isinstance(children, list):
            errors.append(f"Union '{uid}' children must be an array.")
            children = []
        for child in children:
            if child not in chars:
                errors.append(f"Union '{uid}' references unknown child '{child}'.")
                continue
            referenced_characters.add(child)
            if child in members:
                errors.append(f"Union '{uid}' lists member '{child}' as a child.")
            if child in child_owner:
                errors.append(
                    f"Child '{child}' is listed under both '{child_owner[child]}' and '{uid}'."
                )
            child_owner[child] = uid
            for sid in members:
                child_to_parents[child].add(sid)

        if len(members) == 2:
            pair_key = tuple(sorted(members))
            if pair_key in spouse_pair_seen:
                warnings.append(
                    f"Members {members} appear in multiple unions "
                    f"('{spouse_pair_seen[pair_key]}', '{uid}'); confirm this is intentional."
                )
            else:
                spouse_pair_seen[pair_key] = uid

        if isinstance(generation, int) and len(members) >= 2:
            member_generations = [
                (overrides.get(sid) or {}).get("generation")
                for sid in members
                if isinstance((overrides.get(sid) or {}).get("generation"), int)
            ]
            if member_generations and generation < max(member_generations):
                errors.append(
                    f"Union '{uid}' generation {generation} is lower than spouse generation "
                    f"{max(member_generations)}; use the higher spouse generation."
                )

    for cid, override in overrides.items():
        generation = override.get("generation")
        if generation in (0, 1):
            continue
        if (
            mode == "kinship"
            and cid not in child_owner
            and override.get("flankSide") in (None, "center")
        ):
            warnings.append(
                f"'{cid}' has no registered parent union and no flankSide; "
                "compiler will anchor it by declared generation."
            )

    for child, owners in child_owner.items():
        child_gen = (overrides.get(child) or {}).get("generation")
        union_gen = (unions.get(owners) or {}).get("generation")
        if isinstance(child_gen, int) and isinstance(union_gen, int) and child_gen <= union_gen:
            errors.append(
                f"Child '{child}' generation {child_gen} must be greater than union generation {union_gen}."
            )

    cycle = _check_cycle(child_to_parents)
    if cycle:
        errors.append("Biological parent graph contains a cycle: " + " -> ".join(cycle))

    for cid, override in overrides.items():
        if (
            mode == "kinship"
            and override.get("gender") == "female"
            and "mother" not in str(override.get("microParents") or {})
        ):
            warnings.append(f"'{cid}' has no mother label.")

    twin_links = genealogy.get("twinLinks") or []
    if not isinstance(twin_links, list):
        errors.append("genealogy.twinLinks must be an array.")
        twin_links = []
    twin_pairs = set()
    twin_pair_ids = set()
    for link in twin_links:
        if not isinstance(link, dict):
            errors.append("Each twinLink must be an object.")
            continue
        a, b = link.get("a"), link.get("b")
        if a not in chars or b not in chars:
            errors.append(f"twinLink '{link.get('id')}' references unknown character.")
            continue
        if a == b:
            errors.append(f"twinLink '{link.get('id')}' cannot link a character to themself.")
        referenced_characters.update((a, b))
        pair = frozenset((a, b))
        if pair in twin_pairs:
            errors.append(f"Duplicate twinLink between '{a}' and '{b}'.")
        twin_pairs.add(pair)
        link_id = str(link.get("id") or f"{a}:{b}")
        if link_id in twin_pair_ids:
            errors.append(f"Duplicate twinLink id '{link_id}'.")
        twin_pair_ids.add(link_id)
        oa, ob = overrides.get(a) or {}, overrides.get(b) or {}
        if oa.get("generation") != ob.get("generation"):
            errors.append(f"twinLink '{link.get('id')}' must connect the same generation.")
        else:
            order_a, order_b = oa.get("birthOrder"), ob.get("birthOrder")
            if isinstance(order_a, int) and isinstance(order_b, int) and abs(order_a - order_b) != 1:
                errors.append(
                    f"twinLink '{link.get('id')}' connects non-adjacent birthOrder "
                    f"{order_a} and {order_b}."
                )
            elif not isinstance(order_a, int) or not isinstance(order_b, int):
                warnings.append(
                    f"twinLink '{link.get('id')}' lacks birthOrder data; adjacency is unverified."
                )
        tracks_present = bool(
            oa.get("apparentTrack")
            and oa.get("soulTrack")
            and ob.get("apparentTrack")
            and ob.get("soulTrack")
        )
        tracks_opposed = (
            oa.get("apparentTrack") != oa.get("soulTrack")
            and ob.get("apparentTrack") != ob.get("soulTrack")
            and oa.get("apparentTrack") == ob.get("soulTrack")
            and oa.get("soulTrack") == ob.get("apparentTrack")
        )
        if tracks_present and not tracks_opposed:
            errors.append(
                f"twinLink '{link.get('id')}' must use opposite apparentTrack/soulTrack values."
            )

    for cid, override in overrides.items():
        if override.get("apparentTrack") != override.get("soulTrack"):
            has_twin = any(cid in pair for pair in twin_pairs)
            if not has_twin and not override.get("twinGroup"):
                warnings.append(f"'{cid}' has split tracks but is not part of a twinLink.")

    meta_edges = genealogy.get("metanarrativeEdges") or []
    if not isinstance(meta_edges, list):
        errors.append("genealogy.metanarrativeEdges must be an array.")
        meta_edges = []
    for edge in meta_edges:
        if not isinstance(edge, dict):
            errors.append("Each metanarrativeEdge must be an object.")
            continue
        for end in ("source", "target"):
            target = edge.get(end)
            if target not in chars and target not in unions:
                errors.append(f"metanarrativeEdge '{edge.get('id')}' has unknown {end} '{target}'.")
            elif target in chars:
                referenced_characters.add(target)
        if edge.get("type") not in METATYPES:
            errors.append(f"metanarrativeEdge '{edge.get('id')}' has invalid type.")
        style = edge.get("visualStyle")
        if not isinstance(style, dict):
            warnings.append(f"metanarrativeEdge '{edge.get('id')}' has no visualStyle.")

    hub = genealogy.get("disambiguationHub") or []
    if not isinstance(hub, list):
        errors.append("genealogy.disambiguationHub must be an array.")
        hub = []
    seen_hub_names = set()
    seen_hub_members = set()
    for group in hub:
        if not isinstance(group, dict):
            errors.append("Each disambiguationHub entry must be an object.")
            continue
        group_name = str(group.get("groupName") or "").strip()
        if group_name:
            if group_name in seen_hub_names:
                errors.append(f"Duplicate disambiguation group name '{group_name}'.")
            seen_hub_names.add(group_name)
        members = group.get("members") or []
        if len(members) < 2:
            errors.append(f"Disambiguation group '{group.get('groupName')}' needs at least two members.")
        if not group_name:
            errors.append("Disambiguation group is missing groupName.")
        for member in members:
            mid = member.get("id") if isinstance(member, dict) else None
            if mid not in chars:
                errors.append(f"Disambiguation group '{group.get('groupName')}' references unknown '{mid}'.")
            elif not str(member.get("label") or "").strip():
                warnings.append(f"Disambiguation member '{mid}' has an empty label.")
            if mid in chars:
                referenced_characters.add(mid)
                if mid in seen_hub_members:
                    errors.append(
                        f"Disambiguation member '{mid}' appears more than once across the hub."
                    )
                seen_hub_members.add(mid)

    objects_events = genealogy.get("objectsAndEvents")
    if objects_events is not None:
        if not isinstance(objects_events, list):
            errors.append("genealogy.objectsAndEvents must be an array.")
        else:
            for obj_idx, obj in enumerate(objects_events):
                if not isinstance(obj, dict):
                    errors.append(f"objectsAndEvents[{obj_idx}] must be an object.")
                    continue
                oid = obj.get("id")
                if not oid or not isinstance(oid, str):
                    errors.append(f"objectsAndEvents[{obj_idx}] missing non-empty id.")
                for reid in obj.get("relatedEntities") or []:
                    if reid not in chars:
                        errors.append(f"objectsAndEvents '{oid}' references unknown relatedEntity '{reid}'.")
                    else:
                        referenced_characters.add(reid)

    missing_overrides = sorted(cid for cid in referenced_characters if cid in chars and cid not in overrides)
    if missing_overrides:
        message = (
            "Referenced characters missing characterOverrides: "
            + ", ".join(missing_overrides[:8])
            + (" ..." if len(missing_overrides) > 8 else "")
        )
        errors.append(message + ".")

    if mode == "network":
        for cid in chars:
            if cid not in overrides and cid not in referenced_characters:
                warnings.append(
                    f"Character '{cid}' has no genealogy override and is not in the graph."
                )

    layout = genealogy.get("layout")
    if layout is not None:
        try:
            from genealogy_compiler import verify_layout

            layout_issues = verify_layout(dataset, layout)
            errors.extend(layout_issues)
        except ImportError:
            warnings.append("genealogy_compiler is unavailable; geometric layout checks were skipped.")
        except Exception as exc:
            errors.append(f"Layout verification crashed: {exc}")
        if isinstance(layout, dict):
            canvas = layout.get("canvas") or {}
            if not all(_is_pos_number(canvas.get(k)) for k in ("width", "height")):
                errors.append("layout.canvas width/height must be positive numbers.")
            nodes = layout.get("nodes") or {}
            if overrides and set(nodes) != set(overrides):
                missing = sorted(set(overrides) - set(nodes))
                extra = sorted(set(nodes) - set(overrides))
                if missing:
                    errors.append(f"layout.nodes is missing: {', '.join(missing[:8])}.")
                if extra:
                    errors.append(f"layout.nodes has unknown ids: {', '.join(extra[:8])}.")
            if unions and set(layout.get("unions") or {}) != set(unions):
                missing = sorted(set(unions) - set(layout.get("unions") or {}))
                if missing:
                    errors.append(f"layout.unions is missing: {', '.join(missing[:8])}.")
            stats = layout.get("stats") or {}
            for key in ("cardOverlaps", "busOverlaps"):
                if stats.get(key, 0) != 0:
                    errors.append(f"layout.stats.{key} must be 0, got {stats.get(key)}.")
    elif strict:
        errors.append("genealogy.layout is missing; run genealogy-compile first.")

    return not errors, errors, warnings


def validate_genealogy_file(data_path, strict=False):
    path = Path(data_path).resolve()
    if not path.exists():
        return False, [f"Dataset file not found: {path}"], []
    try:
        with open(path, "r", encoding="utf-8") as f:
            dataset = json.load(f)
    except (json.JSONDecodeError, OSError) as exc:
        return False, [f"Could not read dataset: {exc}"], []
    return validate_genealogy_dataset(dataset, strict=strict)


def main():
    import argparse

    parser = argparse.ArgumentParser(description="Validate a genealogy dataset against V3.2.")
    parser.add_argument("--data", "-d", required=True, help="Path to story_data.json")
    parser.add_argument("--strict", action="store_true", help="Require compiled layout")
    args = parser.parse_args()

    ok, errors, warnings = validate_genealogy_file(args.data, strict=args.strict)
    for warning in warnings:
        print(f"WARN  {warning}")
    for error in errors:
        print(f"ERROR {error}")
    if not ok:
        print(f"\nFAILED: {len(errors)} error(s), {len(warnings)} warning(s).")
        sys.exit(1)
    print(f"PASSED: genealogy contract is valid ({len(warnings)} warning(s)).")


if __name__ == "__main__":
    main()
