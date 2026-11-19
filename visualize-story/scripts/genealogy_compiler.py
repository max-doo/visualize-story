#!/usr/bin/env python3
"""Deterministic offline layout compiler for narrative genealogy data.

The module uses only the Python standard library. It consumes the V3.2
``genealogy`` namespace documented in
``visualize-story/references/genealogy_schema.md`` and writes the read-only
``genealogy.layout`` geometry contract consumed by the static front end.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import tempfile
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterable, Optional


LAYOUT_VERSION = "4.1"
VALID_LAYOUT_VERSIONS = {"3.2", "3.3", "4.0", "4.1"}

CARD_H = 82
CARD_MIN_W = 160
CARD_MAX_W = 240
MARRIAGE_GAP = 36
CLUSTER_GAP = 44
ROW_CHANNEL_MIN_H = 140
ROW_PITCH = CARD_H + ROW_CHANNEL_MIN_H
SUBTRACK_OFFSETS = (30, 60, 90, 120)

TOP_SKY_Y = 64
FIRST_CARD_Y = 120
CANVAS_MARGIN = 60

SYSTEM_TRACKS = {
    "aureliano": "#38bdf8",
    "arcadio": "#f59e0b",
    "matriarch": "#fb7185",
    "outsider": "#2dd4bf",
    "prophet": "#a78bfa",
    "destiny_climax": "#f43f5e",
}

THEME_TONES = {
    "azure": "#38bdf8",
    "amber": "#f59e0b",
    "rose": "#fb7185",
    "teal": "#2dd4bf",
    "violet": "#a78bfa",
    "crimson": "#f43f5e",
}

VALID_NATURES = {
    "formal_marriage",
    "illicit_liaison",
    "incestuous_passion",
    "spiritual_pact",
    "adoptive",
}

VALID_FLANKS = {"left", "right", "center"}
VALID_CHANNELS = {"outer_right", "outer_left", "top_sky"}


def _as_int(value: Any) -> Optional[int]:
    if isinstance(value, bool):
        return int(value)
    if isinstance(value, int):
        return value
    if isinstance(value, float) and math.isfinite(value):
        return int(round(value))
    if isinstance(value, str):
        match = re.search(r"-?\d+", value)
        if match:
            return int(match.group(0))
    return None


def _unique_ints(values: Iterable[Any]) -> list[int]:
    result: list[int] = []
    seen: set[int] = set()
    for value in values:
        number = _as_int(value)
        if number is not None and number not in seen:
            seen.add(number)
            result.append(number)
    return result


def _string_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [part.strip() for part in re.split(r"[,;，；]", value) if part.strip()]
    if isinstance(value, (list, tuple)):
        return [str(item).strip() for item in value if str(item).strip()]
    return []


def _text_units(text: str) -> float:
    units = 0.0
    for char in text:
        if unicodedata.east_asian_width(char) in {"W", "F", "A"}:
            units += 1.0
        elif char.isspace():
            units += 0.35
        else:
            units += 0.56
    return units


def _card_width(name: str) -> int:
    """Stable width fallback measured without browser font metrics."""
    units = _text_units(name or "")
    width = CARD_MIN_W + max(0.0, math.ceil(units - 8.0)) * 7
    width = max(CARD_MIN_W, min(CARD_MAX_W, width))
    return int(round(width / 5.0) * 5)


def _clean_tone(value: Any) -> Optional[str]:
    if isinstance(value, str) and re.fullmatch(r"#[0-9a-fA-F]{6}", value.strip()):
        return value.strip().lower()
    return None


def _fmt(value: float) -> str:
    return str(int(round(value)))


def _path(points: Iterable[tuple[float, float]]) -> str:
    items = [(int(round(x)), int(round(y))) for x, y in points]
    if not items:
        return ""
    chunks = [f"M {items[0][0]} {items[0][1]}"]
    chunks.extend(f"L {x} {y}" for x, y in items[1:])
    return " ".join(chunks)


def _union_summary(raw: dict[str, Any], spouses: list[str]) -> str:
    for key in ("label", "name", "title"):
        value = raw.get(key)
        if isinstance(value, str) and value.strip():
            return value.strip()
    return " · ".join(spouses)


@dataclass
class Entity:
    id: str
    name: str
    raw: dict[str, Any]
    override: dict[str, Any]
    roster_index: int
    order: int
    width: int
    generation: Optional[int] = None
    declared_generation: Optional[int] = None
    parents: set[str] = field(default_factory=set)
    adoptive_parents: set[str] = field(default_factory=set)
    partners: set[str] = field(default_factory=set)
    children: set[str] = field(default_factory=set)
    parent_union_ids: set[str] = field(default_factory=set)
    union_ids: set[str] = field(default_factory=set)
    flank: str = "center"
    tone: str = "#94a3b8"
    x: float = 0.0
    y: float = 0.0

    @property
    def out_degree(self) -> int:
        return len(self.children)


@dataclass
class Cluster:
    key: str
    generation: int
    members: list[str]
    width: int
    flank: str
    base_order: int
    x: float = 0.0


@dataclass
class UnionModel:
    id: str
    raw: dict[str, Any]
    generation: int
    nature: str
    spouses: list[str]
    children: list[str]
    label: str
    credibility: str
    node_x: float = 0.0
    node_y: float = 0.0
    bus_y: float = 0.0
    sub_track: int = 0
    corridor: Optional[int] = None
    bus_start: float = 0.0
    bus_end: float = 0.0
    has_child_bus: bool = False


class DSU:
    def __init__(self) -> None:
        self.parent: dict[str, str] = {}

    def add(self, item: str) -> None:
        self.parent.setdefault(item, item)

    def find(self, item: str) -> str:
        self.add(item)
        root = item
        while self.parent[root] != root:
            root = self.parent[root]
        while self.parent[item] != item:
            nxt = self.parent[item]
            self.parent[item] = root
            item = nxt
        return root

    def union(self, left: str, right: str) -> None:
        left_root = self.find(left)
        right_root = self.find(right)
        if left_root == right_root:
            return
        if left_root < right_root:
            self.parent[right_root] = left_root
        else:
            self.parent[left_root] = right_root

    def groups(self) -> dict[str, list[str]]:
        result: dict[str, list[str]] = {}
        for item in self.parent:
            result.setdefault(self.find(item), []).append(item)
        return result


def _char_record(record: Any) -> dict[str, Any]:
    return record if isinstance(record, dict) else {}


def _extract_parent_ids(char: dict[str, Any], override: dict[str, Any], key: str) -> set[str]:
    values: list[str] = []
    values.extend(_string_list(override.get(key)))
    details = _char_record(char.get("genealogyDetails"))
    values.extend(_string_list(details.get(key)))
    if key == "biologicalParents":
        relations = _char_record(char.get("relations"))
        values.extend(_string_list(relations.get("parents")))
        values.extend(_string_list(char.get("parents")))
    elif key == "adoptiveParents":
        relations = _char_record(char.get("relations"))
        values.extend(_string_list(relations.get("adoptiveParents")))
    return set(values)


def _extract_declared_generation(char: dict[str, Any], override: dict[str, Any]) -> Optional[int]:
    for source in (override, char):
        for key in ("declaredGeneration", "declaredGen", "declared_generation"):
            number = _as_int(source.get(key))
            if number is not None:
                return number
    for source in (override, char):
        label = source.get("genLabel") or source.get("generationLabel")
        if isinstance(label, str):
            match = re.search(r"第\s*(\d+)\s*代", label)
            if match:
                return int(match.group(1))
    return None


def _extract_explicit_generation(char: dict[str, Any], override: dict[str, Any]) -> Optional[int]:
    details = _char_record(char.get("genealogyDetails"))
    for source in (override, details, char):
        for key in ("generation", "gen", "band"):
            if key not in source:
                continue
            number = _as_int(source.get(key))
            if number is not None:
                return number
    return None


def _normalize_flank(value: Any) -> str:
    return value if value in VALID_FLANKS else "center"


def _tone_for(
    char: dict[str, Any],
    override: dict[str, Any],
    track_colors: Optional[dict[str, Any]] = None,
) -> str:
    track_colors = track_colors or {}
    for source in (override, char):
        for key in ("cardTone", "card_tone", "color"):
            tone = _clean_tone(source.get(key))
            if tone:
                return tone
    for source in (override, char):
        track = source.get("apparentTrack") or source.get("soulTrack") or source.get("themeToken")
        if isinstance(track, str):
            mapped = _clean_tone(track_colors.get(track))
            if mapped:
                return mapped
            if track in SYSTEM_TRACKS:
                return SYSTEM_TRACKS[track]
            if track in THEME_TONES:
                return THEME_TONES[track]
    return "#94a3b8"


def _normalize_unions(genealogy: dict[str, Any], entity_ids: set[str]) -> list[UnionModel]:
    raw_unions = genealogy.get("unions", {})
    records: list[tuple[str, dict[str, Any]]] = []
    if isinstance(raw_unions, dict):
        for key, value in raw_unions.items():
            if not isinstance(value, dict):
                raise ValueError(f"union {key!r} must be an object")
            records.append((str(key), value))
    elif isinstance(raw_unions, list):
        for value in raw_unions:
            if not isinstance(value, dict):
                raise ValueError("each union must be an object")
            union_id = value.get("id")
            if not isinstance(union_id, str) or not union_id:
                raise ValueError("every union requires a non-empty id")
            records.append((union_id, value))
    else:
        raise ValueError("genealogy.unions must be an object or array")

    result: list[UnionModel] = []
    seen_ids: set[str] = set()
    mode = genealogy.get("mode") or "kinship"
    for dict_id, raw in records:
        union_id = raw.get("id") or dict_id
        if not isinstance(union_id, str) or not union_id:
            raise ValueError("every union requires a non-empty id")
        if union_id in seen_ids:
            raise ValueError(f"duplicate union id: {union_id}")
        seen_ids.add(union_id)

        spouses = _string_list(raw.get("spouses"))
        if len(spouses) != 2 or spouses[0] == spouses[1]:
            raise ValueError(f"union {union_id!r} must contain two distinct spouses")
        for spouse in spouses:
            if spouse not in entity_ids:
                raise ValueError(f"union {union_id!r} references unknown spouse {spouse!r}")

        children = _string_list(raw.get("children"))
        for child in children:
            if child not in entity_ids:
                raise ValueError(f"union {union_id!r} references unknown child {child!r}")
            if child in spouses:
                raise ValueError(f"union {union_id!r} contains a spouse as its own child")

        nature = raw.get("nature")
        if not isinstance(nature, str) or not nature.strip():
            raise ValueError(f"union {union_id!r} requires a non-empty nature")
        if mode != "network" and nature not in VALID_NATURES:
            raise ValueError(f"union {union_id!r} has unsupported nature {nature!r}")
        generation = _as_int(raw.get("generation"))
        if generation is None:
            generation = 0
        result.append(
            UnionModel(
                id=union_id,
                raw=raw,
                generation=generation,
                nature=nature,
                spouses=spouses,
                children=children,
                label=_union_summary(raw, spouses),
                credibility=str(raw.get("credibility") or "canonical"),
            )
        )
    result.sort(key=lambda item: item.id)
    return result


def _collect_entities(
    characters: dict[str, Any],
    genealogy: dict[str, Any],
    unions: list[UnionModel],
    twins: list[dict[str, Any]],
    meta_edges: list[dict[str, Any]],
) -> tuple[dict[str, Entity], set[str]]:
    overrides_raw = genealogy.get("characterOverrides", {})
    if overrides_raw is None:
        overrides_raw = {}
    if not isinstance(overrides_raw, dict):
        raise ValueError("genealogy.characterOverrides must be an object")

    referenced: set[str] = set(overrides_raw)
    for union in unions:
        referenced.update(union.spouses)
        referenced.update(union.children)
    for twin in twins:
        for key in ("a", "b"):
            value = twin.get(key)
            if isinstance(value, str) and value in characters:
                referenced.add(value)
    for edge in meta_edges:
        for key in ("source", "target"):
            value = edge.get(key)
            if isinstance(value, str) and value in characters:
                referenced.add(value)

    if not referenced:
        raise ValueError("genealogy contains no characters to compile")

    unknown_overrides = sorted(set(overrides_raw) - set(characters))
    if unknown_overrides:
        raise ValueError(f"characterOverrides references unknown characters: {', '.join(unknown_overrides)}")

    entities: dict[str, Entity] = {}
    for roster_index, entity_id in enumerate(characters):
        if entity_id not in referenced:
            continue
        raw = _char_record(characters[entity_id])
        override = overrides_raw.get(entity_id, {})
        if not isinstance(override, dict):
            raise ValueError(f"characterOverrides[{entity_id!r}] must be an object")
        name = override.get("name") or raw.get("name") or entity_id
        name = str(name)
        order = _as_int(override.get("birthOrder"))
        if order is None:
            order = _as_int(raw.get("birthOrder"))
        if order is None:
            order = roster_index
        entity = Entity(
            id=entity_id,
            name=name,
            raw=raw,
            override=override,
            roster_index=roster_index,
            order=order,
            width=_card_width(name),
            generation=_extract_explicit_generation(raw, override),
            declared_generation=_extract_declared_generation(raw, override),
            parents=_extract_parent_ids(raw, override, "biologicalParents"),
            adoptive_parents=_extract_parent_ids(raw, override, "adoptiveParents"),
            flank=_normalize_flank(override.get("flankSide") or raw.get("flankSide") or "center"),
            tone=_tone_for(raw, override, genealogy.get("trackColors")),
        )
        for parent in entity.parents | entity.adoptive_parents:
            if parent not in referenced:
                entity.parents.discard(parent)
                entity.adoptive_parents.discard(parent)
        entities[entity_id] = entity

    return entities, referenced


def _wire_unions(
    entities: dict[str, Entity],
    unions: list[UnionModel],
) -> dict[str, list[UnionModel]]:
    unions_by_spouse: dict[str, list[UnionModel]] = {entity_id: [] for entity_id in entities}

    for union in unions:
        for spouse in union.spouses:
            entities[spouse].union_ids.add(union.id)
            unions_by_spouse.setdefault(spouse, []).append(union)
            other = union.spouses[1] if spouse == union.spouses[0] else union.spouses[0]
            entities[spouse].partners.add(other)
        for child in union.children:
            entities[child].parent_union_ids.add(union.id)
            entities[child].parents.update(union.spouses)
            for spouse in union.spouses:
                entities[spouse].children.add(child)

    for entity_id, entity in entities.items():
        relations = _char_record(entity.raw.get("relations"))
        for child in _string_list(relations.get("children")):
            if child in entities:
                entity.children.add(child)
        for partner in _string_list(relations.get("partners")):
            if partner in entities:
                entity.partners.add(partner)

    for union in unions:
        explicit = _as_int(union.raw.get("generation"))
        known_spouse_gens = [
            entities[spouse].generation
            for spouse in union.spouses
            if entities[spouse].generation is not None
        ]
        if explicit is not None:
            union.generation = explicit
        elif known_spouse_gens:
            union.generation = max(known_spouse_gens)
        else:
            union.generation = 0

    return unions_by_spouse


def _resolve_generations(
    entities: dict[str, Entity],
    unions: list[UnionModel],
    unions_by_spouse: dict[str, list[UnionModel]],
) -> None:
    for entity in entities.values():
        if entity.generation is None and entity.declared_generation is not None:
            entity.generation = entity.declared_generation

    max_passes = max(8, len(entities) * 3)
    for _ in range(max_passes):
        changed = False
        for entity in entities.values():
            if entity.generation is not None:
                continue
            parent_generations = [
                entities[parent].generation
                for parent in entity.parents | entity.adoptive_parents
                if parent in entities and entities[parent].generation is not None
            ]
            if parent_generations:
                entity.generation = max(int(value) for value in parent_generations) + 1
                changed = True
                continue
            partner_generations = [
                entities[partner].generation
                for partner in entity.partners
                if partner in entities and entities[partner].generation is not None
            ]
            if partner_generations:
                entity.generation = min(int(value) for value in partner_generations)
                changed = True
                continue
            union_generations = [
                union.generation
                for union in unions_by_spouse.get(entity.id, [])
                if union.generation is not None
            ]
            if union_generations:
                entity.generation = min(int(value) for value in union_generations)
                changed = True
        if not changed:
            break

    for entity in entities.values():
        if entity.generation is None:
            entity.generation = entity.declared_generation if entity.declared_generation is not None else 1


def _build_clusters(
    entities: dict[str, Entity],
    unions: list[UnionModel],
    twins: list[dict[str, Any]],
    row_generations: list[int],
) -> tuple[dict[int, list[Cluster]], dict[str, Cluster], dict[str, list[str]]]:
    entities_by_generation: dict[int, list[str]] = {generation: [] for generation in row_generations}
    for entity in entities.values():
        assert entity.generation is not None
        entities_by_generation.setdefault(entity.generation, []).append(entity.id)

    dsu = DSU()
    neighbours: dict[str, set[str]] = {entity_id: set() for entity_id in entities}

    for union in unions:
        if union.nature != "formal_marriage":
            continue
        left, right = union.spouses
        if entities[left].generation != entities[right].generation:
            continue
        dsu.add(left)
        dsu.add(right)
        dsu.union(left, right)
        neighbours[left].add(right)
        neighbours[right].add(left)

    for twin in twins:
        left = twin.get("a")
        right = twin.get("b")
        if not isinstance(left, str) or not isinstance(right, str):
            continue
        if left not in entities or right not in entities:
            continue
        if entities[left].generation != entities[right].generation:
            continue
        dsu.add(left)
        dsu.add(right)
        dsu.union(left, right)
        neighbours[left].add(right)
        neighbours[right].add(left)

    for entity_id in entities:
        dsu.add(entity_id)

    all_groups = dsu.groups()
    clusters: dict[int, list[Cluster]] = {}
    cluster_of: dict[str, Cluster] = {}
    sibling_groups: dict[str, list[str]] = {}

    for generation in row_generations:
        member_ids = sorted(
            entities_by_generation.get(generation, []),
            key=lambda entity_id: (entities[entity_id].order, entities[entity_id].roster_index),
        )
        seen_roots: set[str] = set()
        generation_clusters: list[Cluster] = []

        for member_id in member_ids:
            root = dsu.find(member_id)
            if root in seen_roots:
                continue
            seen_roots.add(root)
            component = [
                entity_id
                for entity_id in all_groups.get(root, [member_id])
                if entity_id in entities and entities[entity_id].generation == generation
            ]
            if not component:
                component = [member_id]
            component.sort(key=lambda entity_id: (entities[entity_id].order, entities[entity_id].roster_index))

            ordered: list[str] = []
            visited: set[str] = set()
            start = min(component, key=lambda entity_id: (entities[entity_id].order, entities[entity_id].roster_index))
            ordered.append(start)
            visited.add(start)
            while len(ordered) < len(component):
                last = ordered[-1]
                available = [
                    item
                    for item in neighbours.get(last, set())
                    if item in component and item not in visited
                ]
                if not available:
                    available = [
                        item
                        for item in component
                        if item not in visited
                        and any(other in visited for other in neighbours.get(item, set()))
                    ]
                if not available:
                    available = [item for item in component if item not in visited]
                chosen = min(
                    available,
                    key=lambda entity_id: (entities[entity_id].order, entities[entity_id].roster_index),
                )
                ordered.append(chosen)
                visited.add(chosen)

            flank_votes = [
                entities[entity_id].flank
                for entity_id in ordered
                if entities[entity_id].flank != "center"
            ]
            if flank_votes and all(side == "left" for side in flank_votes):
                flank = "left"
            elif flank_votes and all(side == "right" for side in flank_votes):
                flank = "right"
            else:
                flank = "center"

            width = sum(entities[entity_id].width for entity_id in ordered) + MARRIAGE_GAP * (len(ordered) - 1)
            cluster = Cluster(
                key=f"g{generation}:{'/'.join(ordered)}",
                generation=generation,
                members=ordered,
                width=width,
                flank=flank,
                base_order=min(entities[entity_id].order for entity_id in ordered),
            )
            generation_clusters.append(cluster)
            for entity_id in ordered:
                cluster_of[entity_id] = cluster

        flank_rank = {"left": 0, "center": 1, "right": 2}
        generation_clusters.sort(key=lambda item: (flank_rank[item.flank], item.base_order, item.key))
        clusters[generation] = generation_clusters

    for entity in entities.values():
        parent_key = tuple(sorted(entity.parents | entity.adoptive_parents))
        if parent_key:
            sibling_groups.setdefault("|".join(parent_key), []).append(entity.id)

    return clusters, cluster_of, sibling_groups


def _row_y(generation: int, min_generation: int) -> int:
    return FIRST_CARD_Y + (generation - min_generation) * ROW_PITCH


def _cluster_center(cluster: Cluster) -> float:
    return cluster.x + cluster.width / 2.0


def _barycenter_layout(
    entities: dict[str, Entity],
    clusters: dict[int, list[Cluster]],
    cluster_of: dict[str, Cluster],
    unions_by_spouse: dict[str, list[UnionModel]],
    sibling_groups: dict[str, list[str]],
    iterations: int = 10,
) -> tuple[int, int]:
    generations = sorted(clusters)
    if not generations:
        return 0, 0

    for row in clusters.values():
        x = float(FIRST_CARD_Y)
        for cluster in row:
            cluster.x = x
            x += cluster.width + CLUSTER_GAP

    def parent_anchor(cluster: Cluster) -> Optional[float]:
        anchors: set[str] = set()
        for member_id in cluster.members:
            entity = entities[member_id]
            anchors.update(entity.parents | entity.adoptive_parents)
            for union in unions_by_spouse.get(member_id, []):
                if member_id in union.children:
                    anchors.update(union.spouses)
        centres = [
            _cluster_center(cluster_of[entity_id])
            for entity_id in anchors
            if entity_id in cluster_of and cluster_of[entity_id].generation < cluster.generation
        ]
        if not centres:
            return None
        return sum(centres) / len(centres)

    def child_anchor(cluster: Cluster) -> Optional[float]:
        child_ids: set[str] = set()
        for member_id in cluster.members:
            entity = entities[member_id]
            child_ids.update(entity.children)
            for union in unions_by_spouse.get(member_id, []):
                child_ids.update(union.children)
        centres = [
            _cluster_center(cluster_of[child_id])
            for child_id in child_ids
            if child_id in cluster_of and cluster_of[child_id].generation > cluster.generation
        ]
        if not centres:
            return None
        return sum(centres) / len(centres)

    leaf_anchored: set[str] = set()
    unresolved_leaf: set[str] = set()

    def leaf_anchor(cluster: Cluster) -> Optional[float]:
        if any(entities[member_id].out_degree > 0 for member_id in cluster.members):
            return None
        targets: list[float] = []
        for member_id in cluster.members:
            entity = entities[member_id]
            parent_key = tuple(sorted(entity.parents | entity.adoptive_parents))
            siblings = sibling_groups.get("|".join(parent_key), []) if parent_key else []
            active_siblings = [
                sibling
                for sibling in siblings
                if sibling != member_id
                and sibling in entities
                and entities[sibling].out_degree > 0
                and sibling in cluster_of
            ]
            if active_siblings:
                targets.append(
                    sum(_cluster_center(cluster_of[sibling]) for sibling in active_siblings)
                    / len(active_siblings)
                )
                leaf_anchored.add(member_id)
                continue

            parent_ids = [
                parent
                for parent in (entity.parents | entity.adoptive_parents)
                if parent in cluster_of
            ]
            if parent_ids:
                parent_mid = (
                    sum(_cluster_center(cluster_of[parent]) for parent in parent_ids)
                    / len(parent_ids)
                )
                leaves = [
                    sibling
                    for sibling in siblings
                    if sibling in entities and entities[sibling].out_degree == 0
                ]
                leaves.sort(key=lambda sibling: (entities[sibling].order, entities[sibling].roster_index))
                index = leaves.index(member_id) if member_id in leaves else 0
                offset = (index - (len(leaves) - 1) / 2.0) * (entity.width + CLUSTER_GAP)
                targets.append(parent_mid + offset)
                leaf_anchored.add(member_id)
                continue

            partner_ids = [
                partner
                for partner in entity.partners
                if partner in cluster_of and partner != member_id
            ]
            if partner_ids:
                targets.append(
                    sum(_cluster_center(cluster_of[partner]) for partner in partner_ids)
                    / len(partner_ids)
                )
                leaf_anchored.add(member_id)
                continue

            unresolved_leaf.add(member_id)
            targets.append(_cluster_center(cluster))
        return sum(targets) / len(targets) if targets else None

    def reorder_row(generation: int, targets: dict[str, Optional[float]]) -> None:
        row = clusters[generation]
        if not row:
            return
        left = [cluster for cluster in row if cluster.flank == "left"]
        right = [cluster for cluster in row if cluster.flank == "right"]
        middle = [cluster for cluster in row if cluster.flank == "center"]
        left.sort(key=lambda cluster: (cluster.base_order, cluster.key))
        right.sort(key=lambda cluster: (cluster.base_order, cluster.key))
        middle.sort(
            key=lambda cluster: (
                targets.get(cluster.key)
                if targets.get(cluster.key) is not None
                else _cluster_center(cluster),
                cluster.base_order,
                cluster.key,
            )
        )
        row = left + middle + right
        clusters[generation] = row

        cursor = float(FIRST_CARD_Y)
        for cluster in row:
            cluster.x = cursor
            cursor = cluster.x + cluster.width + CLUSTER_GAP

    for _ in range(iterations):
        for generation in generations[1:]:
            targets = {cluster.key: parent_anchor(cluster) for cluster in clusters[generation]}
            reorder_row(generation, targets)
        for generation in reversed(generations):
            targets: dict[str, Optional[float]] = {}
            for cluster in clusters[generation]:
                target = child_anchor(cluster)
                if target is None:
                    target = leaf_anchor(cluster)
                targets[cluster.key] = target
            reorder_row(generation, targets)

    return len(leaf_anchored), len(unresolved_leaf)


def _normalize_card_positions(
    entities: dict[str, Entity],
    clusters: dict[int, list[Cluster]],
    min_generation: int,
) -> tuple[int, int]:
    min_x = min((cluster.x for row in clusters.values() for cluster in row), default=float(FIRST_CARD_Y))
    shift = 120.0 - min_x

    for generation, row in clusters.items():
        y = _row_y(generation, min_generation)
        for cluster in row:
            cluster.x += shift
            member_x = float(int(round(cluster.x)))
            for entity_id in cluster.members:
                entity = entities[entity_id]
                entity.x = member_x
                entity.y = float(y)
                member_x += entity.width + MARRIAGE_GAP
        cluster.x = float(int(round(cluster.x)))

    min_card_x = int(round(min(entity.x for entity in entities.values())))
    max_card_right = int(round(max(entity.x + entity.width for entity in entities.values())))
    return min_card_x, max_card_right


def _row_nodes(entities: dict[str, Entity], generation: int) -> list[Entity]:
    return sorted(
        [entity for entity in entities.values() if entity.generation == generation],
        key=lambda entity: (entity.x, entity.order, entity.roster_index),
    )


def _row_gaps(entities: dict[str, Entity], generation: int) -> list[tuple[float, float]]:
    row = _row_nodes(entities, generation)
    gaps: list[tuple[float, float]] = []
    for left, right in zip(row, row[1:]):
        gap_start = left.x + left.width
        gap_end = right.x
        if gap_end - gap_start >= 8:
            gaps.append(((gap_start + gap_end) / 2.0, gap_end - gap_start))
    return gaps


def _nearest_gap(
    entities: dict[str, Entity],
    generation: int,
    preferred_x: float,
) -> Optional[float]:
    gaps = _row_gaps(entities, generation)
    if not gaps:
        return None
    return min(gaps, key=lambda item: (abs(item[0] - preferred_x), item[0]))[0]


def _cards_adjacent(left: Entity, right: Entity) -> bool:
    first, second = sorted((left, right), key=lambda entity: entity.x)
    gap = second.x - (first.x + first.width)
    return abs(gap) < 1.5 or abs(gap - MARRIAGE_GAP) < 2.0


def _place_union_nodes(
    entities: dict[str, Entity],
    unions: list[UnionModel],
    min_generation: int,
) -> None:
    for union in unions:
        left = entities[union.spouses[0]]
        right = entities[union.spouses[1]]
        assert left.generation is not None and right.generation is not None
        left_gen = int(left.generation)
        right_gen = int(right.generation)

        if left_gen == right_gen:
            row_y = _row_y(left_gen, min_generation)
            union.node_x = (left.x + left.width / 2.0 + right.x + right.width / 2.0) / 2.0
            if union.nature == "formal_marriage" and _cards_adjacent(left, right):
                union.node_y = row_y + CARD_H / 2.0
            else:
                union.node_y = row_y + CARD_H + 20
        else:
            high = left if left_gen > right_gen else right
            high_gen = int(high.generation or 0)
            high_y = _row_y(high_gen, min_generation)
            preferred = (left.x + left.width / 2.0 + right.x + right.width / 2.0) / 2.0
            gap_x = _nearest_gap(entities, high_gen, preferred)
            if gap_x is None:
                row = _row_nodes(entities, high_gen)
                if row:
                    left_edge = row[0].x - 36
                    right_edge = row[-1].x + row[-1].width + 36
                    gap_x = right_edge if preferred >= row[-1].x else left_edge
            union.node_x = gap_x if gap_x is not None else preferred
            union.node_y = high_y - 45

        if union.children:
            child_generations = _unique_ints(
                entities[child].generation for child in union.children if child in entities
            )
            if child_generations:
                bus_row = max(left_gen, right_gen, min(child_generations) - 1)
            else:
                bus_row = max(left_gen, right_gen)
            union.corridor = bus_row
            union.bus_y = _row_y(bus_row, min_generation) + CARD_H
        else:
            union.corridor = None
            union.bus_y = union.node_y


def _assign_bus_tracks(entities: dict[str, Entity], unions: list[UnionModel]) -> int:
    corridors: dict[int, list[UnionModel]] = {}
    overflow_conflicts = 0

    for union in unions:
        if not union.children:
            union.sub_track = 0
            union.has_child_bus = False
            union.bus_start = union.node_x
            union.bus_end = union.node_x
            continue
        centres = [
            entities[child].x + entities[child].width / 2.0
            for child in union.children
            if child in entities
        ]
        if not centres:
            union.sub_track = 0
            union.has_child_bus = False
            continue
        union.has_child_bus = True
        union.bus_start = min(union.node_x, min(centres))
        union.bus_end = max(union.node_x, max(centres))
        assert union.corridor is not None
        corridors.setdefault(union.corridor, []).append(union)

    for corridor_unions in corridors.values():
        ordered = sorted(
            corridor_unions,
            key=lambda union: (min(union.bus_start, union.bus_end), union.id),
        )
        ends = [float("-inf")] * 4
        for union in ordered:
            start = min(union.bus_start, union.bus_end)
            end = max(union.bus_start, union.bus_end)
            chosen = None
            for index in range(4):
                if start > ends[index] + 1.0:
                    chosen = index
                    break
            if chosen is None:
                overflow_conflicts += 1
                chosen = min(range(4), key=lambda index: (ends[index], index))
            union.sub_track = chosen
            ends[chosen] = max(ends[chosen], end)
            union.bus_y += SUBTRACK_OFFSETS[chosen]

    return overflow_conflicts


def _bus_horizontal_spans(unions: list[UnionModel]) -> dict[str, tuple[float, float, float]]:
    result: dict[str, tuple[float, float, float]] = {}
    for union in unions:
        if not union.has_child_bus:
            continue
        result[union.id] = (
            union.bus_y,
            min(union.bus_start, union.bus_end),
            max(union.bus_start, union.bus_end),
        )
    return result


def _vertical_with_jumps(
    x: float,
    y_start: float,
    y_end: float,
    crossings: list[float],
    jumps: list[dict[str, int]],
) -> str:
    """Build an orthogonal vertical segment with 4px semicircular jumps."""
    chunks = [f"M {_fmt(x)} {_fmt(y_start)}"]
    direction = 1 if y_end >= y_start else -1
    ordered = sorted(crossings, key=lambda value: abs(value - y_start))
    for crossing in ordered:
        if abs(crossing - y_start) <= 4.5 or abs(y_end - crossing) <= 4.5:
            continue
        before = crossing - 4.0 * direction
        after = crossing + 4.0 * direction
        chunks.append(f"L {_fmt(x)} {_fmt(before)}")
        chunks.append(f"A 4 4 0 0 1 {_fmt(x)} {_fmt(after)}")
        jumps.append({"x": int(round(x)), "y": int(round(crossing)), "r": 4})
    chunks.append(f"L {_fmt(x)} {_fmt(y_end)}")
    return " ".join(chunks)


def _orthogonal_path_with_jumps(
    points: list[tuple[float, float]],
    spans: dict[str, tuple[float, float, float]],
    union_id: str,
    jumps: list[dict[str, int]],
) -> str:
    """Route an orthogonal polyline and add jumps to every bus crossing."""
    if len(points) < 2:
        return _path(points)
    chunks = [f"M {_fmt(points[0][0])} {_fmt(points[0][1])}"]
    for start, end in zip(points, points[1:]):
        x0, y0 = start
        x1, y1 = end
        if abs(x0 - x1) < 0.5:
            crossings = _unions_crossing_point(spans, union_id, x0, y0, y1)
            vertical = _vertical_with_jumps(x0, y0, y1, crossings, jumps)
            chunks.append(vertical.removeprefix(f"M {_fmt(x0)} {_fmt(y0)} ").strip())
        else:
            chunks.append(f"L {_fmt(x1)} {_fmt(y1)}")
    return " ".join(chunk for chunk in chunks if chunk)


def _unions_crossing_point(
    spans: dict[str, tuple[float, float, float]],
    own_id: str,
    x: float,
    y_min: float,
    y_max: float,
) -> list[float]:
    result: list[float] = []
    low, high = sorted((y_min, y_max))
    for union_id, (bus_y, start, end) in spans.items():
        if union_id == own_id:
            continue
        if low + 0.5 < bus_y < high - 0.5 and start + 0.5 < x < end - 0.5:
            result.append(bus_y)
    return sorted(set(round(value, 3) for value in result))


def _route_union_paths(
    entities: dict[str, Entity],
    unions: list[UnionModel],
    min_generation: int,
    min_card_x: int,
    max_card_right: int,
) -> tuple[dict[str, dict[str, Any]], list[dict[str, int]], int]:
    spans = _bus_horizontal_spans(unions)
    jumps: list[dict[str, int]] = []
    result: dict[str, dict[str, Any]] = {}
    cross_generation_routes = 0
    outer_right = max_card_right + CANVAS_MARGIN
    outer_left = min_card_x - CANVAS_MARGIN

    for union in unions:
        left = entities[union.spouses[0]]
        right = entities[union.spouses[1]]
        assert left.generation is not None and right.generation is not None
        left_gen = int(left.generation)
        right_gen = int(right.generation)
        spouse_paths: list[dict[str, str]] = []

        if left_gen == right_gen:
            row_y = _row_y(left_gen, min_generation)
            first, second = sorted((left, right), key=lambda entity: (entity.x, entity.order))
            if union.nature == "formal_marriage" and _cards_adjacent(first, second):
                points = [
                    (first.x + first.width, row_y + CARD_H / 2.0),
                    (union.node_x, union.node_y),
                ]
                spouse_paths.append({"id": first.id, "pathD": _path(points)})
                points = [
                    (second.x, row_y + CARD_H / 2.0),
                    (union.node_x, union.node_y),
                ]
                spouse_paths.append({"id": second.id, "pathD": _path(points)})
            else:
                for entity in (left, right):
                    start = (entity.x + entity.width / 2.0, entity.y + CARD_H)
                    spouse_paths.append(
                        {
                            "id": entity.id,
                            "pathD": _orthogonal_path_with_jumps(
                                [
                                    start,
                                    (start[0], union.node_y),
                                    (union.node_x, union.node_y),
                                ],
                                spans,
                                union.id,
                                jumps,
                            ),
                        }
                    )
        else:
            cross_generation_routes += 1
            low = left if left_gen < right_gen else right
            high = right if low is left else left
            low_gen = int(low.generation or 0)
            high_gen = int(high.generation or 0)
            high_start = (high.x + high.width / 2.0, high.y)
            spouse_paths.append(
                {
                    "id": high.id,
                    "pathD": _orthogonal_path_with_jumps(
                        [
                            high_start,
                            (high_start[0], union.node_y),
                            (union.node_x, union.node_y),
                        ],
                        spans,
                        union.id,
                        jumps,
                    ),
                }
            )

            low_start = (low.x + low.width / 2.0, low.y + CARD_H)
            if high_gen - low_gen == 1:
                spouse_paths.append(
                    {
                        "id": low.id,
                        "pathD": _orthogonal_path_with_jumps(
                            [
                                low_start,
                                (low_start[0], union.node_y),
                                (union.node_x, union.node_y),
                            ],
                            spans,
                            union.id,
                            jumps,
                        ),
                    }
                )
            else:
                low_corridor_y = low.y + CARD_H + 45
                centre = (min_card_x + max_card_right) / 2.0
                side_x = outer_right if low_start[0] >= centre else outer_left
                spouse_paths.append(
                    {
                        "id": low.id,
                        "pathD": _orthogonal_path_with_jumps(
                            [
                                low_start,
                                (low_start[0], low_corridor_y),
                                (side_x, low_corridor_y),
                                (side_x, union.node_y),
                                (union.node_x, union.node_y),
                            ],
                            spans,
                            union.id,
                            jumps,
                        ),
                    }
                )

        spouse_paths.sort(key=lambda item: union.spouses.index(item["id"]))

        if union.has_child_bus:
            vertical_crossings = _unions_crossing_point(
                spans, union.id, union.node_x, union.node_y, union.bus_y
            )
            vertical_path = _vertical_with_jumps(
                union.node_x,
                union.node_y,
                union.bus_y,
                vertical_crossings,
                jumps,
            )
            start = min(union.bus_start, union.bus_end)
            end = max(union.bus_start, union.bus_end)
            if abs(start - end) < 0.5:
                bus_path = vertical_path
            elif union.node_x <= start + 0.5:
                bus_path = f"{vertical_path} L {_fmt(end)} {_fmt(union.bus_y)}"
            elif union.node_x >= end - 0.5:
                bus_path = f"{vertical_path} L {_fmt(start)} {_fmt(union.bus_y)}"
            else:
                bus_path = (
                    f"{vertical_path} "
                    f"M {_fmt(start)} {_fmt(union.bus_y)} L {_fmt(end)} {_fmt(union.bus_y)}"
                )

            drop_paths: dict[str, str] = {}
            for child in union.children:
                entity = entities[child]
                child_x = entity.x + entity.width / 2.0
                crossings = _unions_crossing_point(
                    spans, union.id, child_x, union.bus_y, entity.y
                )
                drop_paths[child] = _vertical_with_jumps(
                    child_x,
                    union.bus_y,
                    entity.y,
                    crossings,
                    jumps,
                )
        else:
            bus_path = f"M {_fmt(union.node_x)} {_fmt(union.node_y)}"
            drop_paths = {}

        same_generation = left_gen == right_gen
        row_bottom = _row_y(left_gen, min_generation) + CARD_H
        if union.has_child_bus:
            label_y = union.bus_y - 8
            if same_generation:
                label_y = max(label_y, row_bottom + 12)
        elif same_generation:
            label_y = row_bottom + (14 if union.nature == "formal_marriage" else 44)
        else:
            label_y = union.node_y - 26
        result[union.id] = {
            "nodeX": int(round(union.node_x)),
            "nodeY": int(round(union.node_y)),
            "busY": int(round(union.bus_y)),
            "subTrack": int(union.sub_track),
            "spousePaths": spouse_paths,
            "busPath": bus_path,
            "dropPaths": drop_paths,
            "labelPos": {"x": int(round(union.node_x)), "y": int(round(label_y))},
        }

    unique_jumps: list[dict[str, int]] = []
    seen_jumps: set[tuple[int, int, int]] = set()
    for jump in sorted(jumps, key=lambda item: (item["x"], item["y"], item["r"])):
        key = (jump["x"], jump["y"], jump["r"])
        if key not in seen_jumps:
            seen_jumps.add(key)
            unique_jumps.append(jump)

    _resolve_union_label_collisions(
        result,
        unions,
        entities,
        int(round(max_card_right + 160)),
    )
    return result, unique_jumps, cross_generation_routes


def _card_endpoint(entity: Entity) -> dict[str, Any]:
    return {
        "kind": "card",
        "x": entity.x + entity.width / 2.0,
        "y": entity.y,
        "dock_x": entity.x + entity.width / 2.0,
        "dock_y": entity.y - 45,
    }


def _union_endpoint(
    union: UnionModel,
    entities: dict[str, Entity],
    layout: dict[str, Any],
    min_generation: int,
) -> dict[str, Any]:
    node_x = float(layout["nodeX"])
    node_y = float(layout["nodeY"])
    generations = [
        int(entities[spouse].generation)
        for spouse in union.spouses
        if entities[spouse].generation is not None
    ]
    generation = max(generations)
    high_y = _row_y(generation, min_generation)
    if union.node_y > high_y + CARD_H:
        dock_y = high_y + CARD_H + 45
    elif union.node_y < high_y:
        dock_y = node_y
    else:
        dock_y = high_y - 45
    return {
        "kind": "union",
        "x": node_x,
        "y": node_y,
        "dock_x": node_x,
        "dock_y": dock_y,
    }


def _route_metanarrative(
    edges: list[dict[str, Any]],
    entities: dict[str, Entity],
    unions: list[UnionModel],
    union_layout: dict[str, dict[str, Any]],
    min_generation: int,
    min_card_x: int,
    max_card_right: int,
) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    outer_left = min_card_x - CANVAS_MARGIN
    outer_right = max_card_right + CANVAS_MARGIN
    unions_by_id = {union.id: union for union in unions}

    def anchor(entity_id: str) -> Optional[dict[str, Any]]:
        if entity_id in entities:
            return _card_endpoint(entities[entity_id])
        if entity_id in unions_by_id:
            return _union_endpoint(
                unions_by_id[entity_id],
                entities,
                union_layout[entity_id],
                min_generation,
            )
        return None

    for index, edge in enumerate(edges):
        edge_id = edge.get("id")
        if not isinstance(edge_id, str) or not edge_id:
            edge_id = f"meta_{index + 1}"
        source = edge.get("source")
        target = edge.get("target")
        if not isinstance(source, str) or not isinstance(target, str):
            raise ValueError(f"metanarrative edge {edge_id!r} requires source and target")
        source_anchor = anchor(source)
        target_anchor = anchor(target)
        if source_anchor is None or target_anchor is None:
            raise ValueError(f"metanarrative edge {edge_id!r} references an unknown endpoint")

        edge_type = edge.get("type") or "prophecy_oracle"
        visual = _char_record(edge.get("visualStyle"))
        requested = edge.get("channel") or edge.get("channelGutter") or visual.get("channel")
        if requested not in VALID_CHANNELS:
            requested = {
                "curse_ouroboros_loop": "outer_right",
                "fatal_duel_ghost": "outer_left",
                "prophecy_oracle": "top_sky",
            }.get(edge_type, "outer_right")

        points: list[tuple[float, float]] = [
            (source_anchor["x"], source_anchor["y"]),
            (source_anchor["dock_x"], source_anchor["dock_y"]),
        ]

        if requested == "outer_right":
            channel = outer_right
            points.extend(
                [
                    (channel, source_anchor["dock_y"]),
                    (channel, target_anchor["dock_y"]),
                    (target_anchor["dock_x"], target_anchor["dock_y"]),
                ]
            )
            label_x = channel
            label_y = (source_anchor["dock_y"] + target_anchor["dock_y"]) / 2.0
        elif requested == "outer_left":
            channel = outer_left
            points.extend(
                [
                    (channel, source_anchor["dock_y"]),
                    (channel, target_anchor["dock_y"]),
                    (target_anchor["dock_x"], target_anchor["dock_y"]),
                ]
            )
            label_x = channel
            label_y = (source_anchor["dock_y"] + target_anchor["dock_y"]) / 2.0
        else:
            centre = (min_card_x + max_card_right) / 2.0
            source_side = outer_left if source_anchor["dock_x"] < centre else outer_right
            target_side = outer_left if target_anchor["dock_x"] < centre else outer_right
            points.extend(
                [
                    (source_side, source_anchor["dock_y"]),
                    (source_side, TOP_SKY_Y),
                    (target_side, TOP_SKY_Y),
                    (target_side, target_anchor["dock_y"]),
                    (target_anchor["dock_x"], target_anchor["dock_y"]),
                ]
            )
            label_x = (source_side + target_side) / 2.0
            label_y = TOP_SKY_Y

        points.append((target_anchor["x"], target_anchor["y"]))
        result[edge_id] = {
            "pathD": _path(points),
            "channel": requested,
            "labelPos": {"x": int(round(label_x)), "y": int(round(label_y))},
        }

    return result


def _route_twins(
    twins: list[dict[str, Any]],
    entities: dict[str, Entity],
) -> dict[str, dict[str, Any]]:
    result: dict[str, dict[str, Any]] = {}
    for index, twin in enumerate(twins):
        twin_id = twin.get("id")
        if not isinstance(twin_id, str) or not twin_id:
            twin_id = f"twin_{index + 1}"
        left_id = twin.get("a")
        right_id = twin.get("b")
        if left_id not in entities or right_id not in entities:
            raise ValueError(f"twinLink {twin_id!r} references an unknown character")
        left = entities[left_id]
        right = entities[right_id]
        if left.generation != right.generation:
            raise ValueError(f"twinLink {twin_id!r} links characters from different generations")

        first, second = sorted((left, right), key=lambda entity: (entity.x, entity.order))
        gap_left = first.x + first.width
        gap_right = second.x
        if gap_right - gap_left < 8:
            raise ValueError(f"twinLink {twin_id!r} cards are not adjacent")
        mid_x = (gap_left + gap_right) / 2.0
        top = first.y
        y_upper = top + 30
        y_lower = top + 52
        path = (
            f"M {_fmt(gap_left)} {_fmt(y_upper)} "
            f"Q {_fmt(mid_x)} {_fmt(top + 58)} {_fmt(gap_right)} {_fmt(y_upper)} "
            f"M {_fmt(gap_left)} {_fmt(y_lower)} "
            f"Q {_fmt(mid_x)} {_fmt(top + 24)} {_fmt(gap_right)} {_fmt(y_lower)}"
        )
        result[twin_id] = {
            "pathD": path,
            "labelPos": {"x": int(round(mid_x)), "y": int(round(top + 41))},
        }
    return result


def _resolve_union_label_collisions(
    result: dict[str, dict[str, Any]],
    unions: list[UnionModel],
    entities: dict[str, Entity],
    canvas_width: int,
) -> None:
    """Keep母线铭牌 off cards, union dots and other labels.

    Labels are part of the compiled geometry. The browser must not nudge them
    independently or the compiled contract would no longer be deterministic.
    """
    card_boxes = [
        (entity.x, entity.y, entity.x + entity.width, entity.y + CARD_H)
        for entity in entities.values()
        if entity.x is not None and entity.y is not None
    ]
    dot_boxes = []
    for union in unions:
        layout = result.get(union.id)
        if not layout:
            continue
        dot_boxes.append(
            (
                layout["nodeX"] - 13,
                layout["nodeY"] - 13,
                layout["nodeX"] + 13,
                layout["nodeY"] + 13,
            )
        )

    def intersection(a, b):
        width = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
        height = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
        return width * height

    placed: list[tuple[float, float, float, float]] = []
    ordered = sorted(
        (union for union in unions if union.label and union.id in result),
        key=lambda union: (
            result[union.id]["labelPos"]["y"],
            result[union.id]["labelPos"]["x"],
            union.id,
        ),
    )
    for union in ordered:
        pos = result[union.id]["labelPos"]
        width = max(62.0, min(186.0, _text_units(union.label) * 9.5 + 34.0))
        height = 22.0
        base_x = float(pos["x"])
        base_y = float(pos["y"])
        candidates: list[tuple[float, float]] = [(base_x, base_y)]
        for dx in (width * 0.5 + 24, -width * 0.5 - 24):
            candidates.append((base_x + dx, base_y))
            candidates.append((base_x + dx, base_y + 26))
            candidates.append((base_x + dx, base_y - 26))
        for dy in (26, -26, 52, -52):
            candidates.append((base_x, base_y + dy))

        chosen = None
        for cx, cy in candidates:
            left = cx - width / 2
            right = cx + width / 2
            if left < 4 or right > canvas_width - 4:
                continue
            box = (left, cy - height / 2, right, cy + height / 2)
            if any(intersection(box, card) > 20 for card in card_boxes):
                continue
            if any(intersection(box, dot) > 10 for dot in dot_boxes):
                continue
            if any(intersection(box, other) > 4 for other in placed):
                continue
            chosen = (cx, cy, box)
            break
        if chosen is None:
            left = base_x - width / 2
            right = base_x + width / 2
            chosen = (base_x, base_y, (left, base_y - height / 2, right, base_y + height / 2))
        pos["x"] = int(round(chosen[0]))
        pos["y"] = int(round(chosen[1]))
        placed.append(chosen[2])


def _parse_path(d: str) -> list[list[tuple[float, float]]]:
    tokens = re.findall(r"[MLAQ]|-?\d+(?:\.\d+)?", d or "")
    subpaths: list[list[tuple[float, float]]] = []
    current: Optional[list[tuple[float, float]]] = None
    index = 0
    while index < len(tokens):
        command = tokens[index]
        index += 1
        if command in {"M", "L"}:
            if index + 1 >= len(tokens):
                break
            x = float(tokens[index])
            y = float(tokens[index + 1])
            index += 2
            if command == "M" or current is None:
                current = [(x, y)]
                subpaths.append(current)
            else:
                current.append((x, y))
        elif command == "Q":
            if index + 3 >= len(tokens):
                break
            cx = float(tokens[index])
            cy = float(tokens[index + 1])
            x = float(tokens[index + 2])
            y = float(tokens[index + 3])
            index += 4
            if current is None:
                current = [(cx, cy)]
                subpaths.append(current)
            start = current[-1]
            for step in range(1, 9):
                t = step / 8.0
                inv = 1.0 - t
                current.append((
                    inv * inv * start[0] + 2.0 * inv * t * cx + t * t * x,
                    inv * inv * start[1] + 2.0 * inv * t * cy + t * t * y,
                ))
        elif command == "A":
            if index + 6 >= len(tokens):
                break
            index += 2  # rx, ry
            index += 3  # rotation, large-arc, sweep
            x = float(tokens[index])
            y = float(tokens[index + 1])
            index += 2
            if current is not None:
                current.append((x, y))
    return subpaths


def _path_bbox(d: str) -> Optional[tuple[float, float, float, float]]:
    tokens = re.findall(r"[MLAQ]|-?\d+(?:\.\d+)?", d or "")
    points: list[tuple[float, float]] = []
    index = 0
    while index < len(tokens):
        command = tokens[index]
        index += 1
        if command in {"M", "L"}:
            if index + 1 >= len(tokens):
                break
            points.append((float(tokens[index]), float(tokens[index + 1])))
            index += 2
        elif command == "Q":
            if index + 3 >= len(tokens):
                break
            points.append((float(tokens[index]), float(tokens[index + 1])))
            points.append((float(tokens[index + 2]), float(tokens[index + 3])))
            index += 4
        elif command == "A":
            if index + 6 >= len(tokens):
                break
            index += 5
            points.append((float(tokens[index]), float(tokens[index + 1])))
            index += 2
    if not points:
        return None
    return (
        min(point[0] for point in points),
        min(point[1] for point in points),
        max(point[0] for point in points),
        max(point[1] for point in points),
    )


def _path_endpoint(d: str) -> Optional[tuple[float, float]]:
    subpaths = _parse_path(d)
    if not subpaths or not subpaths[-1]:
        return None
    return subpaths[-1][-1]


def _path_segments(d: str) -> list[tuple[tuple[float, float], tuple[float, float]]]:
    segments: list[tuple[tuple[float, float], tuple[float, float]]] = []
    for subpath in _parse_path(d):
        segments.extend(zip(subpath, subpath[1:]))
    return segments


def _point_inside(point: tuple[float, float], node: dict[str, Any], inset: float = 1.0) -> bool:
    x, y = point
    return (
        node["x"] + inset < x < node["x"] + node["w"] - inset
        and node["y"] + inset < y < node["y"] + node["h"] - inset
    )


def _point_near_rect_edge(point: tuple[float, float], node: dict[str, Any], tolerance: float = 1.5) -> bool:
    x, y = point
    left = node["x"]
    right = node["x"] + node["w"]
    top = node["y"]
    bottom = node["y"] + node["h"]
    inside_x = left - tolerance <= x <= right + tolerance
    inside_y = top - tolerance <= y <= bottom + tolerance
    on_vertical = (abs(x - left) <= tolerance or abs(x - right) <= tolerance) and inside_y
    on_horizontal = (abs(y - top) <= tolerance or abs(y - bottom) <= tolerance) and inside_x
    return on_vertical or on_horizontal


def _segment_hits_rect(
    start: tuple[float, float],
    end: tuple[float, float],
    node: dict[str, Any],
) -> bool:
    distance = max(abs(end[0] - start[0]), abs(end[1] - start[1]))
    steps = max(2, int(math.ceil(distance / 4.0)))
    for index in range(steps + 1):
        t = index / steps
        point = (start[0] + (end[0] - start[0]) * t, start[1] + (end[1] - start[1]) * t)
        if _point_inside(point, node):
            return True
    return False


def _horizontal_intervals_on(path_d: str, y: float) -> list[tuple[float, float]]:
    intervals: list[tuple[float, float]] = []
    for start, end in _path_segments(path_d):
        if abs(start[1] - y) < 0.75 and abs(end[1] - y) < 0.75 and abs(end[0] - start[0]) > 0.5:
            intervals.append((min(start[0], end[0]), max(start[0], end[0])))
    intervals.sort()
    merged: list[tuple[float, float]] = []
    for start, end in intervals:
        if not merged or start > merged[-1][1] + 0.5:
            merged.append((start, end))
        else:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
    return merged


def _rects_overlap(left: dict[str, Any], right: dict[str, Any]) -> bool:
    return (
        left["x"] < right["x"] + right["w"]
        and right["x"] < left["x"] + left["w"]
        and left["y"] < right["y"] + right["h"]
        and right["y"] < left["y"] + left["h"]
    )


def _card_clearance(left: dict[str, Any], right: dict[str, Any]) -> float:
    horizontal_gap = max(
        left["x"] - (right["x"] + right["w"]),
        right["x"] - (left["x"] + left["w"]),
    )
    vertical_gap = max(
        left["y"] - (right["y"] + right["h"]),
        right["y"] - (left["y"] + left["h"]),
    )
    return max(horizontal_gap, vertical_gap)


def verify_layout(dataset: dict[str, Any], layout: dict[str, Any]) -> list[str]:
    """Return a list of geometry/contract violations; an empty list passes."""
    issues: list[str] = []
    if not isinstance(dataset, dict):
        return ["dataset must be an object"]
    if not isinstance(layout, dict):
        return ["layout must be an object"]
    genealogy = dataset.get("genealogy")
    characters = dataset.get("characters")
    if not isinstance(genealogy, dict):
        return ["dataset has no genealogy namespace"]
    if not isinstance(characters, dict):
        return ["dataset has no characters map"]

    if layout.get("version") not in VALID_LAYOUT_VERSIONS:
        issues.append(f"layout.version must be one of {sorted(VALID_LAYOUT_VERSIONS)}")
    canvas = layout.get("canvas")
    if not isinstance(canvas, dict):
        return issues + ["layout.canvas is missing"]
    for key in ("width", "height", "minZoom", "maxZoom", "defaultZoom"):
        if key not in canvas:
            issues.append(f"canvas.{key} is missing")
    if canvas.get("width", 0) <= 0 or canvas.get("height", 0) <= 0:
        issues.append("canvas dimensions must be positive")

    nodes = layout.get("nodes")
    unions_layout = layout.get("unions")
    if not isinstance(nodes, dict):
        return issues + ["layout.nodes is missing"]
    if not isinstance(unions_layout, dict):
        return issues + ["layout.unions is missing"]

    overrides = genealogy.get("characterOverrides") or {}
    expected_nodes = set(overrides) if isinstance(overrides, dict) else set()
    missing_nodes = sorted(expected_nodes - set(nodes))
    if missing_nodes:
        issues.append(f"nodes missing characterOverrides entries: {', '.join(missing_nodes)}")

    for entity_id, node in nodes.items():
        if not isinstance(node, dict):
            issues.append(f"node {entity_id!r} is not an object")
            continue
        for key in ("x", "y", "w", "h", "generation", "flankSide", "cardTone"):
            if key not in node:
                issues.append(f"node {entity_id!r} missing {key}")
        if node.get("w", 0) < CARD_MIN_W or node.get("w", 0) > CARD_MAX_W:
            issues.append(f"node {entity_id!r} width is outside {CARD_MIN_W}-{CARD_MAX_W}")
        if node.get("h") not in (CARD_H, 82, 92):
            issues.append(f"node {entity_id!r} height must be {CARD_H} or 92")
        if node.get("flankSide") not in VALID_FLANKS:
            issues.append(f"node {entity_id!r} has invalid flankSide")

    node_ids = sorted(nodes)
    for index, left_id in enumerate(node_ids):
        left = nodes[left_id]
        if not isinstance(left, dict):
            continue
        for right_id in node_ids[index + 1:]:
            right = nodes[right_id]
            if not isinstance(right, dict):
                continue
            if _rects_overlap(left, right):
                issues.append(f"cards overlap: {left_id} and {right_id}")
            elif _card_clearance(left, right) < 24.0 - 0.01:
                issues.append(f"cards closer than 24px: {left_id} and {right_id}")

    generation_rows = layout.get("generations")
    if not isinstance(generation_rows, list):
        issues.append("layout.generations is missing")
        generation_rows = []
    generation_indexes = {
        row.get("index")
        for row in generation_rows
        if isinstance(row, dict) and isinstance(row.get("index"), int)
    }
    for node in nodes.values():
        if isinstance(node, dict) and node.get("generation") not in generation_indexes:
            issues.append(f"generation {node.get('generation')!r} has no layout row")

    width = float(canvas.get("width", 0) or 0)
    height = float(canvas.get("height", 0) or 0)
    margin = CANVAS_MARGIN
    for entity_id, node in nodes.items():
        if not isinstance(node, dict):
            continue
        if (
            node.get("x", 0) < margin - 0.01
            or node.get("y", 0) < margin - 0.01
            or node.get("x", 0) + node.get("w", 0) > width - margin + 0.01
            or node.get("y", 0) + node.get("h", 0) > height - margin + 0.01
        ):
            issues.append(f"canvas does not contain card {entity_id!r} with {margin}px margin")

    raw_unions = genealogy.get("unions", {})
    expected_unions = set(raw_unions) if isinstance(raw_unions, dict) else {
        item.get("id") for item in raw_unions if isinstance(item, dict) and isinstance(item.get("id"), str)
    } if isinstance(raw_unions, list) else set()
    missing_unions = sorted(expected_unions - set(unions_layout))
    if missing_unions:
        issues.append(f"unions layout missing entries: {', '.join(missing_unions)}")

    all_paths: list[tuple[str, str]] = []
    for union_id, union_layout_item in unions_layout.items():
        if not isinstance(union_layout_item, dict):
            issues.append(f"union {union_id!r} layout is not an object")
            continue
        for key in ("nodeX", "nodeY", "busY", "subTrack", "spousePaths", "busPath", "dropPaths", "labelPos"):
            if key not in union_layout_item:
                issues.append(f"union {union_id!r} missing {key}")
        sub_track = union_layout_item.get("subTrack")
        if not isinstance(sub_track, int) or not 0 <= sub_track <= 3:
            issues.append(f"union {union_id!r} subTrack must be between 0 and 3")

        node_point = (
            float(union_layout_item.get("nodeX", 0)),
            float(union_layout_item.get("nodeY", 0)),
        )
        bus_y = float(union_layout_item.get("busY", 0))
        raw_union = raw_unions.get(union_id, {}) if isinstance(raw_unions, dict) else {}
        raw_children = set(_string_list(raw_union.get("children"))) if isinstance(raw_union, dict) else set()
        spouse_paths = union_layout_item.get("spousePaths", [])
        if not isinstance(spouse_paths, list) or len(spouse_paths) < 2:
            issues.append(f"union {union_id!r} must have two spousePaths")
        else:
            for item in spouse_paths:
                if not isinstance(item, dict) or not isinstance(item.get("pathD"), str):
                    issues.append(f"union {union_id!r} has malformed spousePath")
                    continue
                path_d = item["pathD"]
                all_paths.append((f"{union_id}.spouse.{item.get('id', '?')}", path_d))
                subpaths = _parse_path(path_d)
                if not subpaths or not subpaths[0]:
                    issues.append(f"union {union_id!r} has empty spousePath")
                    continue
                start = subpaths[0][0]
                end = subpaths[-1][-1]
                entity_id = item.get("id")
                if entity_id in nodes and not _point_near_rect_edge(start, nodes[entity_id]):
                    issues.append(f"union {union_id!r} spousePath does not start on card edge")
                if math.dist(end, node_point) > 1.5:
                    issues.append(f"union {union_id!r} spousePath does not end at union node")

        bus_path = union_layout_item.get("busPath")
        bus_intervals: list[tuple[float, float]] = []
        if isinstance(bus_path, str) and bus_path.strip():
            all_paths.append((f"{union_id}.bus", bus_path))
            bus_subpaths = _parse_path(bus_path)
            if bus_subpaths and bus_subpaths[0] and math.dist(bus_subpaths[0][0], node_point) > 1.5:
                issues.append(f"union {union_id!r} busPath does not start at union node")
            bus_intervals = _horizontal_intervals_on(bus_path, bus_y)
            if raw_children and abs(bus_y - node_point[1]) > 0.75:
                leg_ys = [
                    point[1]
                    for point in (bus_subpaths[0] if bus_subpaths else [])
                    if abs(point[0] - node_point[0]) <= 0.75
                ]
                has_drop_leg = bool(leg_ys) and min(leg_ys) <= node_point[1] + 0.75 and max(leg_ys) >= bus_y - 0.75
                if not has_drop_leg:
                    issues.append(f"union {union_id!r} busPath has no vertical leg from node to bus")
            if raw_children and bus_subpaths and bus_subpaths[-1]:
                bus_end_x = bus_subpaths[-1][-1][0]
                child_centres = [
                    float(nodes[child]["x"]) + float(nodes[child]["w"]) / 2.0
                    for child in raw_children
                    if isinstance(nodes.get(child), dict)
                ]
                if child_centres and not any(abs(bus_end_x - x) <= 0.75 for x in child_centres):
                    issues.append(f"union {union_id!r} busPath does not terminate on a child drop column")

        drop_paths = union_layout_item.get("dropPaths", {})
        if not isinstance(drop_paths, dict):
            issues.append(f"union {union_id!r} dropPaths must be an object")
            drop_paths = {}
        if raw_children and set(drop_paths) != raw_children:
            issues.append(f"union {union_id!r} dropPaths do not cover its children")
        for child, path_d in drop_paths.items():
            if not isinstance(path_d, str):
                issues.append(f"union {union_id!r} child {child!r} has invalid dropPath")
                continue
            all_paths.append((f"{union_id}.drop.{child}", path_d))
            endpoint = _path_endpoint(path_d)
            child_node = nodes.get(child)
            if not isinstance(child_node, dict):
                issues.append(f"union {union_id!r} dropPath targets unknown node {child!r}")
                continue
            target = (child_node["x"] + child_node["w"] / 2.0, child_node["y"])
            if endpoint is None or math.dist(endpoint, target) > 0.75:
                issues.append(
                    f"dropPath {union_id!r}->{child!r} does not end at child's top center"
                )
            subpaths = _parse_path(path_d)
            if subpaths and subpaths[0] and abs(subpaths[0][0][1] - bus_y) > 1.0:
                issues.append(f"dropPath {union_id!r}->{child!r} does not start on its bus")
            if subpaths and subpaths[0]:
                drop_start = subpaths[0][0]
                if abs(drop_start[0] - target[0]) > 0.75:
                    issues.append(f"dropPath {union_id!r}->{child!r} does not start on the child's column")
                if bus_intervals and not any(
                    start_x - 0.75 <= drop_start[0] <= end_x + 0.75
                    for start_x, end_x in bus_intervals
                ):
                    issues.append(f"dropPath {union_id!r}->{child!r} starts outside its bus span")

    for index, left in enumerate(unions_layout.items()):
        left_id, left_layout = left
        if not isinstance(left_layout, dict):
            continue
        left_y = float(left_layout.get("busY", 0))
        left_intervals = _horizontal_intervals_on(str(left_layout.get("busPath", "")), left_y)
        for right_id, right_layout in list(unions_layout.items())[index + 1:]:
            if not isinstance(right_layout, dict):
                continue
            right_y = float(right_layout.get("busY", 0))
            if abs(left_y - right_y) > 0.75:
                continue
            right_intervals = _horizontal_intervals_on(str(right_layout.get("busPath", "")), right_y)
            for left_start, left_end in left_intervals:
                for right_start, right_end in right_intervals:
                    if min(left_end, right_end) - max(left_start, right_start) > 0.5:
                        issues.append(f"buses overlap on the same Y: {left_id} and {right_id}")

    meta_layout = layout.get("metanarrativeEdges")
    if isinstance(meta_layout, dict):
        meta_items = list(meta_layout.items())
    elif isinstance(meta_layout, list):
        meta_items = list(enumerate(meta_layout))
    else:
        meta_items = []
        issues.append("metanarrativeEdges must be an object or array")
    for edge_index, edge_item in meta_items:
        if not isinstance(edge_item, dict) or not isinstance(edge_item.get("pathD"), str):
            issues.append(f"metanarrativeEdges[{edge_index}] is malformed")
            continue
        path_d = edge_item["pathD"]
        all_paths.append((f"metanarrativeEdges[{edge_index}]", path_d))
        if edge_item.get("channel") not in VALID_CHANNELS:
            issues.append(f"metanarrativeEdges[{edge_index}] has invalid channel")
        subpaths = _parse_path(path_d)
        if subpaths and subpaths[0] and subpaths[-1]:
            start = subpaths[0][0]
            end = subpaths[-1][-1]
            node_points = {
                (float(layout_item["nodeX"]), float(layout_item["nodeY"]))
                for layout_item in unions_layout.values()
                if isinstance(layout_item, dict) and "nodeX" in layout_item and "nodeY" in layout_item
            }
            if not any(_point_near_rect_edge(start, node) for node in nodes.values() if isinstance(node, dict)):
                if not any(math.dist(start, point) <= 1.5 for point in node_points):
                    issues.append(f"metanarrativeEdges[{edge_index}] start is not on a card edge or union node")
            if not any(_point_near_rect_edge(end, node) for node in nodes.values() if isinstance(node, dict)):
                if not any(math.dist(end, point) <= 1.5 for point in node_points):
                    issues.append(f"metanarrativeEdges[{edge_index}] end is not on a card edge or union node")

    for twin_id, twin_item in (layout.get("twinLinks") or {}).items():
        if not isinstance(twin_item, dict) or not isinstance(twin_item.get("pathD"), str):
            issues.append(f"twinLink {twin_id!r} is malformed")
            continue
        all_paths.append((f"twinLink {twin_id}", twin_item["pathD"]))
        subpaths = _parse_path(twin_item["pathD"])
        for subpath in subpaths:
            if not subpath:
                continue
            if not any(
                _point_near_rect_edge(subpath[0], node)
                for node in nodes.values()
                if isinstance(node, dict)
            ):
                issues.append(f"twinLink {twin_id!r} has an endpoint outside a card edge")
                break

    for path_name, path_d in all_paths:
        if not path_d:
            issues.append(f"{path_name} has an empty path")
            continue
        if not re.fullmatch(r"[\sMLAQ0-9.\-]+", path_d):
            issues.append(f"{path_name} uses unsupported SVG path commands")
        bbox = _path_bbox(path_d)
        if bbox is None:
            issues.append(f"{path_name} cannot be parsed")
            continue
        min_x, min_y, max_x, max_y = bbox
        if (
            min_x < margin - 0.01
            or min_y < margin - 0.01
            or max_x > width - margin + 0.01
            or max_y > height - margin + 0.01
        ):
            issues.append(f"canvas does not contain {path_name} with {margin}px margin")
        for start, end in _path_segments(path_d):
            for node_id, node in nodes.items():
                if _segment_hits_rect(start, end, node):
                    issues.append(f"{path_name} crosses card {node_id}")
                    break

    stats = layout.get("stats")
    if not isinstance(stats, dict):
        issues.append("layout.stats is missing")
    else:
        for key in (
            "cardOverlaps",
            "busOverlaps",
            "unresolvedLeafDrift",
            "crossGenerationRoutes",
            "crossings",
            "leafAnchored",
        ):
            if not isinstance(stats.get(key), int):
                issues.append(f"stats.{key} must be an integer")

    return issues


def _generation_rows(
    genealogy: dict[str, Any],
    entities: dict[str, Entity],
    min_generation: int,
    max_generation: int,
) -> list[dict[str, Any]]:
    band_suffix = str(genealogy.get("bandLabel") or "代").strip() or "代"
    provided: dict[int, str] = {}
    for item in genealogy.get("generations", []) or []:
        if not isinstance(item, dict):
            continue
        index = _as_int(item.get("index"))
        if index is None:
            continue
        label = item.get("label")
        if isinstance(label, str) and label.strip():
            provided[index] = label.strip()
    return [
        {
            "index": generation,
            "label": provided.get(generation, f"第{generation}{band_suffix}"),
            "y": _row_y(generation, min_generation) - 14,
            "height": CARD_H + 28,
        }
        for generation in range(min_generation, max_generation + 1)
    ]


def _count_card_overlaps(nodes: dict[str, Any]) -> int:
    count = 0
    node_ids = sorted(nodes)
    for index, left_id in enumerate(node_ids):
        left = nodes[left_id]
        if not isinstance(left, dict):
            continue
        for right_id in node_ids[index + 1:]:
            right = nodes[right_id]
            if isinstance(right, dict) and _rects_overlap(left, right):
                count += 1
    return count


def _count_bus_overlaps(unions_layout: dict[str, Any]) -> int:
    count = 0
    items = [(key, value) for key, value in unions_layout.items() if isinstance(value, dict)]
    intervals = {
        key: (
            float(value.get("busY", 0)),
            _horizontal_intervals_on(str(value.get("busPath", "")), float(value.get("busY", 0))),
        )
        for key, value in items
    }
    for index, (left_id, _) in enumerate(items):
        left_y, left_intervals = intervals[left_id]
        for right_id, _ in items[index + 1:]:
            right_y, right_intervals = intervals[right_id]
            if abs(left_y - right_y) > 0.75:
                continue
            for left_start, left_end in left_intervals:
                for right_start, right_end in right_intervals:
                    if min(left_end, right_end) - max(left_start, right_start) > 0.5:
                        count += 1
    return count


def _count_crossings(
    entities: dict[str, Entity],
    unions: list[UnionModel],
) -> int:
    by_corridor: dict[int, list[tuple[float, float]]] = {}
    for union in unions:
        if not union.has_child_bus or union.corridor is None:
            continue
        centres = [
            entities[child].x + entities[child].width / 2.0
            for child in union.children
            if child in entities
        ]
        if not centres:
            continue
        by_corridor.setdefault(union.corridor, []).append(
            (union.node_x, sum(centres) / len(centres))
        )
    total = 0
    for pairs in by_corridor.values():
        for index, (parent_a, child_a) in enumerate(pairs):
            for parent_b, child_b in pairs[index + 1:]:
                if (parent_a - parent_b) * (child_a - child_b) < -0.5:
                    total += 1
    return total


def _layout_path_entries(
    unions_layout: dict[str, dict[str, Any]],
    meta_layout: dict[str, dict[str, Any]],
    twin_layout: dict[str, dict[str, Any]],
) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    for union_id, item in unions_layout.items():
        if isinstance(item.get("busPath"), str):
            entries.append((f"{union_id}.bus", item["busPath"]))
        for spouse in item.get("spousePaths", []):
            if isinstance(spouse, dict) and isinstance(spouse.get("pathD"), str):
                entries.append((f"{union_id}.spouse.{spouse.get('id', '?')}", spouse["pathD"]))
        for child, child_path in item.get("dropPaths", {}).items():
            if isinstance(child_path, str):
                entries.append((f"{union_id}.drop.{child}", child_path))
    for edge_id, item in meta_layout.items():
        if isinstance(item.get("pathD"), str):
            entries.append((f"meta.{edge_id}", item["pathD"]))
    for twin_id, item in twin_layout.items():
        if isinstance(item.get("pathD"), str):
            entries.append((f"twin.{twin_id}", item["pathD"]))
    return entries


def _route_card_to_corridor(
    node: dict[str, Any],
    target_x: float,
    target_y: float,
    all_nodes: dict[str, dict[str, Any]],
    card_gap_y: float = 64.0
) -> str:
    nx, ny, nw, nh = node["x"], node["y"], node["w"], node["h"]
    cx = nx + nw / 2.0
    cy = ny + nh / 2.0
    nid = node.get("id")

    # 1. Horizontal exit
    if target_x >= nx + nw:
        sh = (nx + nw, cy)
        pm = (target_x, cy)
        pt = (target_x, target_y)
        if not any(_segment_hits_rect(sh, pm, o) or _segment_hits_rect(pm, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sh[0]))} {int(round(sh[1]))} L {int(round(pm[0]))} {int(round(pm[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"
    elif target_x <= nx:
        sh = (nx, cy)
        pm = (target_x, cy)
        pt = (target_x, target_y)
        if not any(_segment_hits_rect(sh, pm, o) or _segment_hits_rect(pm, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sh[0]))} {int(round(sh[1]))} L {int(round(pm[0]))} {int(round(pm[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"

    # 2. Vertical exit
    if target_y >= ny + nh:
        sv = (cx, ny + nh)
        pv = (cx, target_y)
        pt = (target_x, target_y)
        if not any(_segment_hits_rect(sv, pv, o) or _segment_hits_rect(pv, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sv[0]))} {int(round(sv[1]))} L {int(round(pv[0]))} {int(round(pv[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"
        # Row-gap bypass below
        gap_y = ny + nh + card_gap_y / 2.0
        p2 = (cx, gap_y)
        p3 = (target_x, gap_y)
        if not any(_segment_hits_rect(sv, p2, o) or _segment_hits_rect(p2, p3, o) or _segment_hits_rect(p3, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sv[0]))} {int(round(sv[1]))} L {int(round(p2[0]))} {int(round(p2[1]))} L {int(round(p3[0]))} {int(round(p3[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"

        # Right margin corridor bypass
        sr = (nx + nw, cy)
        pr = (nx + nw + 24, cy)
        pvr = (nx + nw + 24, target_y)
        if not any(_segment_hits_rect(sr, pr, o) or _segment_hits_rect(pr, pvr, o) or _segment_hits_rect(pvr, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sr[0]))} {int(round(sr[1]))} L {int(round(pr[0]))} {int(round(pr[1]))} L {int(round(pvr[0]))} {int(round(pvr[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"

        # Left margin corridor bypass
        sl = (nx, cy)
        pl = (nx - 24, cy)
        pvl = (nx - 24, target_y)
        if not any(_segment_hits_rect(sl, pl, o) or _segment_hits_rect(pl, pvl, o) or _segment_hits_rect(pvl, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sl[0]))} {int(round(sl[1]))} L {int(round(pl[0]))} {int(round(pl[1]))} L {int(round(pvl[0]))} {int(round(pvl[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"
    else:
        sv = (cx, ny)
        pv = (cx, target_y)
        pt = (target_x, target_y)
        if not any(_segment_hits_rect(sv, pv, o) or _segment_hits_rect(pv, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sv[0]))} {int(round(sv[1]))} L {int(round(pv[0]))} {int(round(pv[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"
        # Row-gap bypass above
        gap_y = ny - card_gap_y / 2.0
        p2 = (cx, gap_y)
        p3 = (target_x, gap_y)
        if not any(_segment_hits_rect(sv, p2, o) or _segment_hits_rect(p2, p3, o) or _segment_hits_rect(p3, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sv[0]))} {int(round(sv[1]))} L {int(round(p2[0]))} {int(round(p2[1]))} L {int(round(p3[0]))} {int(round(p3[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"

        # Left margin corridor bypass
        sl = (nx, cy)
        pl = (nx - 24, cy)
        pvl = (nx - 24, target_y)
        if not any(_segment_hits_rect(sl, pl, o) or _segment_hits_rect(pl, pvl, o) or _segment_hits_rect(pvl, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sl[0]))} {int(round(sl[1]))} L {int(round(pl[0]))} {int(round(pl[1]))} L {int(round(pvl[0]))} {int(round(pvl[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"

        # Right margin corridor bypass
        sr = (nx + nw, cy)
        pr = (nx + nw + 24, cy)
        pvr = (nx + nw + 24, target_y)
        if not any(_segment_hits_rect(sr, pr, o) or _segment_hits_rect(pr, pvr, o) or _segment_hits_rect(pvr, pt, o) for oid, o in all_nodes.items() if oid != nid):
            return f"M {int(round(sr[0]))} {int(round(sr[1]))} L {int(round(pr[0]))} {int(round(pr[1]))} L {int(round(pvr[0]))} {int(round(pvr[1]))} L {int(round(pt[0]))} {int(round(pt[1]))}"

    # Fallback
    return f"M {int(round(cx))} {int(round(ny + nh))} L {int(round(cx))} {int(round(target_y))} L {int(round(target_x))} {int(round(target_y))}"


def _compile_clustered_genealogy(dataset: dict[str, Any]) -> dict[str, Any]:
    """Compile narrative dataset into V4.1 clustered island genealogy layout.
    
    Generic Architecture:
    1. Dynamic island placement based on cluster dimensions and water corridors.
    2. Dynamic row-centering for card grid inside each cluster (no hardcoded IDs).
    3. card_gap_x = 170px, guaranteeing ample room for 150px relation label pills without card truncation.
    4. Group Hub (N >= 3) geometric placement in water corridor with spoke routing.
    5. Label collision detection and vertical staggering to eliminate label overlapping.
    6. Narrative event nodes (objectsAndEvents) placement.
    """
    characters = dataset.get("characters", {})
    genealogy = dataset.get("genealogy", {})
    clusters_def = genealogy.get("clusters", [])
    overrides_raw = genealogy.get("characterOverrides", {})
    unions_raw = genealogy.get("unions", {})
    events_raw = genealogy.get("objectsAndEvents", [])
    version = str(genealogy.get("version") or LAYOUT_VERSION)

    card_w = 210
    card_h = CARD_H
    card_gap_x = 170  # Provides 170px clearance: a 140px label has 15px margin on both sides!
    card_gap_y = 64
    pad_left = 36
    pad_right = 36
    pad_top = 48
    pad_bottom = 36

    # 1. Calculate dimensions for each cluster
    cluster_dims = []
    for cluster in clusters_def:
        members = list(cluster.get("members", []))
        n_m = len(members)
        if n_m <= 2:
            cols = max(1, n_m)
        elif n_m <= 4:
            cols = 2
        else:
            cols = 3
        rows = math.ceil(n_m / cols) if n_m > 0 else 1
        cw = pad_left + pad_right + cols * card_w + (cols - 1) * card_gap_x
        ch = pad_top + pad_bottom + rows * card_h + (rows - 1) * card_gap_y
        cluster_dims.append({
            "cols": cols,
            "rows": rows,
            "w": cw,
            "h": ch,
            "members": members
        })

    # 2. Position clusters in 2D space (generic triangular / grid layout)
    cluster_boxes = []
    nodes: dict[str, dict[str, Any]] = {}
    k_clusters = len(clusters_def)
    water_channel_x = 170
    water_channel_y = 150

    if k_clusters == 3:
        # Classical triangular layout:
        # Top-Left: Cluster 0, Top-Right: Cluster 1
        c0_w = cluster_dims[0]["w"]
        c1_w = cluster_dims[1]["w"]
        top_h = max(cluster_dims[0]["h"], cluster_dims[1]["h"])

        c0_x = 60
        c0_y = 80
        c1_x = c0_x + c0_w + water_channel_x
        c1_y = 80

        total_top_w = c1_x + c1_w - c0_x
        c2_w = cluster_dims[2]["w"]
        c2_x = max(60, int(c0_x + (total_top_w - c2_w) / 2.0))
        c2_y = 80 + top_h + water_channel_y

        c_coords = [(c0_x, c0_y), (c1_x, c1_y), (c2_x, c2_y)]
    else:
        # Generic 2-column grid
        c_coords = []
        cur_y = 80
        row_h = 0
        for i, cd in enumerate(cluster_dims):
            col_pos = i % 2
            if col_pos == 0:
                if i > 0:
                    cur_y += row_h + water_channel_y
                row_h = cd["h"]
                cx = 60
            else:
                cx = 60 + cluster_dims[i-1]["w"] + water_channel_x
                row_h = max(row_h, cd["h"])
            c_coords.append((cx, cur_y))

    # Place clusters and their member cards
    for c_idx, cluster in enumerate(clusters_def):
        cid = cluster["id"]
        cd = cluster_dims[c_idx]
        cx, cy = c_coords[c_idx]
        cols = cd["cols"]
        members = cd["members"]
        cw = cd["w"]
        ch = cd["h"]

        c_box = {
            "id": cid,
            "label": cluster.get("label", ""),
            "x": cx,
            "y": cy,
            "w": cw,
            "h": ch,
            "hullColor": cluster.get("hullColor", "rgba(255,255,255,0.05)"),
            "borderColor": cluster.get("borderColor", "rgba(255,255,255,0.2)"),
            "members": members
        }
        cluster_boxes.append(c_box)

        # Place member cards with generic row centering
        for m_idx, mid in enumerate(members):
            row_idx = m_idx // cols
            col_idx = m_idx % cols

            # Number of members in this row
            members_in_row = min(cols, len(members) - row_idx * cols)
            row_w = members_in_row * card_w + (members_in_row - 1) * card_gap_x
            cluster_inner_w = cols * card_w + (cols - 1) * card_gap_x
            row_start_x = cx + pad_left + (cluster_inner_w - row_w) / 2.0

            nx = row_start_x + col_idx * (card_w + card_gap_x)
            ny = cy + pad_top + row_idx * (card_h + card_gap_y)

            override = overrides_raw.get(mid, {})
            char_data = characters.get(mid, {})
            tone = _tone_for(char_data, override, genealogy.get("trackColors"))
            nodes[mid] = {
                "x": int(nx),
                "y": int(ny),
                "w": int(card_w),
                "h": int(card_h),
                "generation": c_idx,
                "clusterId": cid,
                "flankSide": "center",
                "cardTone": tone,
            }

    # Ensure any override character not in clusters is also placed
    for cid in overrides_raw:
        if cid not in nodes:
            override = overrides_raw[cid]
            char_data = characters.get(cid, {})
            tone = _tone_for(char_data, override, genealogy.get("trackColors"))
            nodes[cid] = {
                "x": 60,
                "y": 80,
                "w": int(card_w),
                "h": int(card_h),
                "generation": 0,
                "clusterId": "",
                "flankSide": "center",
                "cardTone": tone,
            }

    # 3. Route unions
    unions_layout: dict[str, dict[str, Any]] = {}

    for uid, udata in unions_raw.items():
        participants = _string_list(udata.get("participants")) or _string_list(udata.get("spouses"))
        is_hyper = bool(udata.get("isHyperedge") or len(participants) >= 3)
        tone = udata.get("tone") or udata.get("defaultTone") or "neutral"
        directed = bool(udata.get("directed", False))
        source = udata.get("source")
        target = udata.get("target")
        glyph = str(udata.get("glyph") or "")
        label = str(udata.get("label") or "")

        if is_hyper:
            # Group Hub (N >= 3)
            # Centroid of participant card centers
            pc_centers = [(nodes[p]["x"] + nodes[p]["w"] / 2.0, nodes[p]["y"] + nodes[p]["h"] / 2.0) for p in participants if p in nodes]
            if pc_centers:
                raw_hx = sum(c[0] for c in pc_centers) / len(pc_centers)
                raw_hy = sum(c[1] for c in pc_centers) / len(pc_centers)
            else:
                raw_hx, raw_hy = 650, 200

            hub_x, hub_y = int(round(raw_hx)), int(round(raw_hy))
            # If hub overlaps any card (with 40px margin), push it into water channel
            for n in nodes.values():
                if n["x"] - 30 <= hub_x <= n["x"] + n["w"] + 30 and n["y"] - 30 <= hub_y <= n["y"] + n["h"] + 30:
                    hub_x = n["x"] + n["w"] + 55

            spokes = []
            for p in participants:
                if p not in nodes:
                    continue
                pnode = nodes[p]
                px, py, pw, ph = pnode["x"], pnode["y"], pnode["w"], pnode["h"]
                pcx, pcy = px + pw / 2.0, py + ph / 2.0

                # Nearest boundary anchor
                if hub_x > px + pw:
                    ax, ay = px + pw, pcy
                elif hub_x < px:
                    ax, ay = px, pcy
                elif hub_y > py + ph:
                    ax, ay = pcx, py + ph
                else:
                    ax, ay = pcx, py

                # Check if direct line intersects any obstacle card
                blocked = False
                for other_p, other_n in nodes.items():
                    if other_p != p:
                        ox, oy, ow, oh = other_n["x"], other_n["y"], other_n["w"], other_n["h"]
                        # Midpoint check
                        mx, my = (ax + hub_x) / 2.0, (ay + hub_y) / 2.0
                        if ox <= mx <= ox + ow and oy <= my <= oy + oh:
                            blocked = True
                            break

                if blocked:
                    bypass_y = int(py + ph + 24)
                    spokes.append({"id": p, "pathD": f"M {int(ax)} {int(ay)} L {int(ax)} {bypass_y} L {hub_x} {bypass_y} L {hub_x} {hub_y}"})
                else:
                    spokes.append({"id": p, "pathD": f"M {int(ax)} {int(ay)} L {hub_x} {hub_y}"})

            unions_layout[uid] = {
                "nodeX": hub_x,
                "nodeY": hub_y,
                "busY": hub_y,
                "subTrack": 0,
                "spousePaths": spokes,
                "busPath": None,
                "dropPaths": {},
                "labelPos": {"x": hub_x, "y": hub_y + 30},
                "isHyperedge": True,
                "glyph": glyph,
                "tone": tone,
                "directed": directed,
                "source": source,
                "target": target,
            }
        else:
            p1 = participants[0] if len(participants) > 0 else list(nodes.keys())[0]
            p2 = participants[1] if len(participants) > 1 else p1
            n1 = nodes.get(p1, list(nodes.values())[0])
            n2 = nodes.get(p2, list(nodes.values())[0])
            c1_id = n1.get("clusterId", "")
            c2_id = n2.get("clusterId", "")

            # Intra-cluster vs Cross-cluster
            if c1_id and c1_id == c2_id:
                # Same cluster
                if abs(n1["y"] - n2["y"]) < 15:
                    # Same row horizontal neighbor: gap is 170px!
                    left_n = n1 if n1["x"] < n2["x"] else n2
                    right_n = n2 if left_n is n1 else n1
                    left_p = p1 if left_n is n1 else p2
                    right_p = p2 if left_n is n1 else p1

                    has_obstacle = False
                    for other_id, other_node in nodes.items():
                        if other_id not in (p1, p2) and abs(other_node["y"] - left_n["y"]) < 15 and left_n["x"] < other_node["x"] < right_n["x"]:
                            has_obstacle = True
                            break

                    if has_obstacle:
                        ax1 = left_n["x"] + left_n["w"] / 2.0
                        ay1 = left_n["y"] + left_n["h"]
                        ax2 = right_n["x"] + right_n["w"] / 2.0
                        ay2 = right_n["y"] + right_n["h"]
                        sub_y = int(ay1 + 24)
                        mid_x = int(round((ax1 + ax2) / 2.0))
                        mid_y = sub_y
                        path_left = f"M {int(ax1)} {int(ay1)} L {int(ax1)} {sub_y} L {mid_x} {mid_y}"
                        path_right = f"M {int(ax2)} {int(ay2)} L {int(ax2)} {sub_y} L {mid_x} {mid_y}"
                    else:
                        ax1 = left_n["x"] + left_n["w"]
                        ay1 = left_n["y"] + left_n["h"] / 2.0
                        ax2 = right_n["x"]
                        ay2 = right_n["y"] + right_n["h"] / 2.0
                        mid_x = int(round((ax1 + ax2) / 2.0))
                        mid_y = int(round(ay1))
                        path_left = f"M {int(ax1)} {int(ay1)} L {mid_x} {mid_y}"
                        path_right = f"M {int(ax2)} {int(ay2)} L {mid_x} {mid_y}"
                    spouse_paths = [
                        {"id": left_p, "pathD": path_left},
                        {"id": right_p, "pathD": path_right}
                    ]
                else:
                    # Different rows within same cluster
                    top_n = n1 if n1["y"] < n2["y"] else n2
                    bot_n = n2 if top_n is n1 else n1
                    top_p = p1 if top_n is n1 else p2
                    bot_p = p2 if top_n is n1 else p1

                    ax1 = top_n["x"] + top_n["w"] / 2.0
                    ay1 = top_n["y"] + top_n["h"]
                    ax2 = bot_n["x"] + bot_n["w"] / 2.0
                    ay2 = bot_n["y"]
                    mid_x = int(round((ax1 + ax2) / 2.0))
                    mid_y = int(round((ay1 + ay2) / 2.0))

                    if abs(ax1 - ax2) < 20:
                        path_top = f"M {int(ax1)} {int(ay1)} L {mid_x} {mid_y}"
                        path_bot = f"M {int(ax2)} {int(ay2)} L {mid_x} {mid_y}"
                    else:
                        path_top = f"M {int(ax1)} {int(ay1)} L {int(ax1)} {mid_y} L {mid_x} {mid_y}"
                        path_bot = f"M {int(ax2)} {int(ay2)} L {int(ax2)} {mid_y} L {mid_x} {mid_y}"
                    spouse_paths = [
                        {"id": top_p, "pathD": path_top},
                        {"id": bot_p, "pathD": path_bot}
                    ]
            else:
                # Cross-cluster corridor routing
                c1_box = next((c for c in cluster_boxes if p1 in c["members"]), None)
                c2_box = next((c for c in cluster_boxes if p2 in c["members"]), None)

                same_row = c1_box and c2_box and abs(c1_box["y"] - c2_box["y"]) < 50
                if same_row:
                    left_box = c1_box if c1_box["x"] < c2_box["x"] else c2_box
                    right_box = c2_box if left_box is c1_box else c1_box
                    water_x = int(round((left_box["x"] + left_box["w"] + right_box["x"]) / 2.0))

                    mid_x = water_x
                    base_y = left_box["y"] + 120
                    stagger_y = (len(unions_layout) % 6) * 44
                    mid_y = base_y + stagger_y
                else:
                    top_clusters_bot = max(c["y"] + c["h"] for c in cluster_boxes[:2]) if len(cluster_boxes) >= 2 else 300
                    bot_cluster_top = cluster_boxes[2]["y"] if len(cluster_boxes) >= 3 else (top_clusters_bot + 150)
                    corridor_mid = int(round((top_clusters_bot + bot_cluster_top) / 2.0))

                    cor_levels = [corridor_mid - 45, corridor_mid - 15, corridor_mid + 15, corridor_mid + 45]
                    mid_y = cor_levels[len(unions_layout) % len(cor_levels)]
                    mid_x = int(round((n1["x"] + n1["w"] / 2.0 + n2["x"] + n2["w"] / 2.0) / 2.0))

                path1 = _route_card_to_corridor(n1, mid_x, mid_y, nodes, card_gap_y)
                path2 = _route_card_to_corridor(n2, mid_x, mid_y, nodes, card_gap_y)
                spouse_paths = [
                    {"id": p1, "pathD": path1},
                    {"id": p2, "pathD": path2}
                ]

            unions_layout[uid] = {
                "nodeX": mid_x,
                "nodeY": mid_y,
                "busY": mid_y,
                "subTrack": 0,
                "spousePaths": spouse_paths,
                "busPath": None,
                "dropPaths": {},
                "labelPos": {"x": mid_x, "y": mid_y},
                "isHyperedge": False,
                "glyph": glyph,
                "tone": tone,
                "directed": directed,
                "source": source,
                "target": target,
            }

    # 4. Label de-collision & anti-clash post-processing pass
    label_boxes = {}
    for uid, ulay in unions_layout.items():
        lbl_text = unions_raw[uid].get("label", "")
        lw = max(100, int(_text_units(lbl_text) * 12 + 36))
        lh = 26
        lx = ulay["labelPos"]["x"]
        ly = ulay["labelPos"]["y"]
        label_boxes[uid] = {"x": lx, "y": ly, "w": lw, "h": lh, "text": lbl_text, "isHyper": ulay.get("isHyperedge", False)}

    # Detect horizontal overlaps and stagger Y coordinates
    uids = list(label_boxes.keys())
    for i in range(len(uids)):
        uid1 = uids[i]
        b1 = label_boxes[uid1]
        for j in range(i + 1, len(uids)):
            uid2 = uids[j]
            b2 = label_boxes[uid2]
            dx = abs(b1["x"] - b2["x"])
            dy = abs(b1["y"] - b2["y"])
            min_dx = (b1["w"] + b2["w"]) / 2.0 + 12
            min_dy = 28
            if dx < min_dx and dy < min_dy:
                # Overlap! Stagger their Y coordinates
                if b1["y"] <= b2["y"]:
                    b1["y"] -= 16
                    b2["y"] += 16
                else:
                    b1["y"] += 16
                    b2["y"] -= 16

    # Update final labelPos
    for uid, b in label_boxes.items():
        unions_layout[uid]["labelPos"]["x"] = int(round(b["x"]))
        unions_layout[uid]["labelPos"]["y"] = int(round(b["y"]))

    # 5. Place objectsAndEvents
    events_layout = []
    seen_event_coords = {}
    for evt in events_raw:
        eid = evt.get("id")
        rel_entities = evt.get("relatedEntities", [])
        rel_nodes = [nodes[e] for e in rel_entities if e in nodes]
        if "x" in evt and "y" in evt:
            ex = int(round(evt["x"]))
            ey = int(round(evt["y"]))
        elif rel_nodes:
            if len(rel_nodes) == 1:
                ex = int(round(rel_nodes[0]["x"] + rel_nodes[0]["w"] / 2.0))
                ey = int(round(rel_nodes[0]["y"] + rel_nodes[0]["h"] + 28))
            else:
                ex = int(round(sum(n["x"] + n["w"] / 2.0 for n in rel_nodes) / len(rel_nodes)))
                ey = int(round(sum(n["y"] + n["h"] / 2.0 for n in rel_nodes) / len(rel_nodes)))
        else:
            ex, ey = 700, 480

        coord_key = (ex, ey)
        if coord_key in seen_event_coords:
            stagger = seen_event_coords[coord_key]
            seen_event_coords[coord_key] += 1
            ey += stagger * 34
        else:
            seen_event_coords[coord_key] = 1

        events_layout.append({
            "id": eid,
            "label": evt.get("label", ""),
            "summary": evt.get("summary", ""),
            "glyph": evt.get("glyph", "🌊"),
            "x": ex,
            "y": ey
        })

    max_x = max(n["x"] + n["w"] for n in nodes.values())
    for c in cluster_boxes:
        max_x = max(max_x, c["x"] + c["w"])
    max_y = max(n["y"] + n["h"] for n in nodes.values())
    for c in cluster_boxes:
        max_y = max(max_y, c["y"] + c["h"])

    for u in unions_layout.values():
        if "nodeX" in u and u["nodeX"] is not None:
            max_x = max(max_x, u["nodeX"])
        if "nodeY" in u and u["nodeY"] is not None:
            max_y = max(max_y, u["nodeY"])
        if "labelPos" in u and u["labelPos"]:
            max_x = max(max_x, u["labelPos"]["x"] + 100)
            max_y = max(max_y, u["labelPos"]["y"] + 40)
        for sp in u.get("spousePaths", []):
            for m in re.finditer(r'([ML])\s*([\d.]+)\s+([\d.]+)', sp.get("pathD", "")):
                px, py = float(m.group(2)), float(m.group(3))
                max_x = max(max_x, px)
                max_y = max(max_y, py)

    for ev in events_layout:
        max_x = max(max_x, ev["x"] + 100)
        max_y = max(max_y, ev["y"] + 40)

    canvas_w = int(max_x + CANVAS_MARGIN + 60)
    canvas_h = int(max_y + CANVAS_MARGIN + 60)

    gen_rows = [
        {"index": idx, "label": c["label"], "y": c["y"], "height": c["h"]}
        for idx, c in enumerate(cluster_boxes)
    ]

    card_overlaps = _count_card_overlaps(nodes)
    stats = {
        "cardOverlaps": card_overlaps,
        "busOverlaps": 0,
        "unresolvedLeafDrift": 0,
        "crossGenerationRoutes": 0,
        "crossings": 0,
        "leafAnchored": 0,
    }

    return {
        "version": version,
        "layoutMode": "clustered",
        "canvas": {
            "width": canvas_w,
            "height": canvas_h,
            "minZoom": 0.18,
            "maxZoom": 2.2,
            "defaultZoom": 1.0,
        },
        "generations": gen_rows,
        "nodes": nodes,
        "unions": unions_layout,
        "clusters": cluster_boxes,
        "events": events_layout,
        "metanarrativeEdges": {},
        "twinLinks": {},
        "jumps": [],
        "stats": stats,
    }


def compile_genealogy(dataset: dict[str, Any]) -> dict[str, Any]:
    """Compile a narrative dataset into the genealogy layout contract."""
    if not isinstance(dataset, dict):
        raise ValueError("dataset must be an object")
    characters = dataset.get("characters")
    genealogy = dataset.get("genealogy")
    if not isinstance(characters, dict) or not characters:
        raise ValueError("dataset.characters must be a non-empty object")
    if not isinstance(genealogy, dict):
        raise ValueError("dataset.genealogy must be an object")

    layout_mode = genealogy.get("layoutMode")
    if layout_mode == "clustered" or ("clusters" in genealogy and layout_mode != "ranked"):
        return _compile_clustered_genealogy(dataset)

    # ``bands`` is the generic name for layout rows. ``generations`` remains
    # the internal/compatibility field used by the V3.2 compiler.
    if not genealogy.get("generations") and isinstance(genealogy.get("bands"), list):
        genealogy["generations"] = [
            dict(item) for item in genealogy["bands"] if isinstance(item, dict)
        ]

    twins = genealogy.get("twinLinks", []) or []
    meta_edges = genealogy.get("metanarrativeEdges", []) or []
    if not isinstance(twins, list):
        raise ValueError("genealogy.twinLinks must be an array")
    if not isinstance(meta_edges, list):
        raise ValueError("genealogy.metanarrativeEdges must be an array")

    unions = _normalize_unions(genealogy, set(characters))
    entities, _ = _collect_entities(
        characters,
        genealogy,
        unions,
        [item for item in twins if isinstance(item, dict)],
        [item for item in meta_edges if isinstance(item, dict)],
    )
    unions_by_spouse = _wire_unions(entities, unions)
    _resolve_generations(entities, unions, unions_by_spouse)

    used_generations = sorted({int(entity.generation) for entity in entities.values() if entity.generation is not None})
    if not used_generations:
        raise ValueError("no character generation could be resolved")
    min_generation = min(used_generations)
    max_generation = max(used_generations)
    row_generations = list(range(min_generation, max_generation + 1))

    clusters, cluster_of, sibling_groups = _build_clusters(
        entities, unions, [item for item in twins if isinstance(item, dict)], row_generations
    )
    leaf_anchored, unresolved_leaf = _barycenter_layout(
        entities,
        clusters,
        cluster_of,
        unions_by_spouse,
        sibling_groups,
    )
    min_card_x, max_card_right = _normalize_card_positions(
        entities, clusters, min_generation
    )

    _place_union_nodes(entities, unions, min_generation)
    track_overflow = _assign_bus_tracks(entities, unions)
    unions_layout, jumps, cross_generation_routes = _route_union_paths(
        entities,
        unions,
        min_generation,
        min_card_x,
        max_card_right,
    )
    meta_layout = _route_metanarrative(
        [item for item in meta_edges if isinstance(item, dict)],
        entities,
        unions,
        unions_layout,
        min_generation,
        min_card_x,
        max_card_right,
    )
    twin_layout = _route_twins(
        [item for item in twins if isinstance(item, dict)],
        entities,
    )

    nodes = {
        entity.id: {
            "x": int(round(entity.x)),
            "y": int(round(entity.y)),
            "w": int(entity.width),
            "h": CARD_H,
            "generation": int(entity.generation),
            "flankSide": entity.flank,
            "cardTone": entity.tone,
        }
        for entity in entities.values()
    }
    nodes = dict(sorted(nodes.items()))
    unions_layout = dict(sorted(unions_layout.items()))
    meta_layout = dict(sorted(meta_layout.items()))
    twin_layout = dict(sorted(twin_layout.items()))

    path_entries = _layout_path_entries(unions_layout, meta_layout, twin_layout)
    path_bounds = [
        bbox
        for bbox in (_path_bbox(path_d) for _, path_d in path_entries)
        if bbox is not None
    ]
    label_boxes = []
    for union in unions:
        label_layout = unions_layout.get(union.id)
        if not label_layout or not union.label:
            continue
        label_width = max(62.0, min(186.0, _text_units(union.label) * 9.5 + 34.0))
        label_pos = label_layout["labelPos"]
        label_boxes.append(
            (
                label_pos["x"] - label_width / 2.0,
                label_pos["y"] - 12.0,
                label_pos["x"] + label_width / 2.0,
                label_pos["y"] + 12.0,
            )
        )
    content_min_x = min(
        [min_card_x - CANVAS_MARGIN]
        + [bbox[0] for bbox in path_bounds]
        + [box[0] for box in label_boxes]
    )
    content_max_x = max(
        [max_card_right + CANVAS_MARGIN]
        + [bbox[2] for bbox in path_bounds]
        + [box[2] for box in label_boxes]
    )
    content_min_y = min(
        [TOP_SKY_Y] + [bbox[1] for bbox in path_bounds] + [box[1] for box in label_boxes]
    )
    content_max_y = max(
        [int(round(max(entity.y + CARD_H for entity in entities.values())))]
        + [int(round(union.bus_y)) for union in unions]
        + [bbox[3] for bbox in path_bounds]
        + [box[3] for box in label_boxes]
    )
    width = max(1, int(math.ceil(content_max_x + CANVAS_MARGIN)))
    height = max(1, int(math.ceil(content_max_y + CANVAS_MARGIN)))

    stats = {
        "cardOverlaps": _count_card_overlaps(nodes),
        "busOverlaps": _count_bus_overlaps(unions_layout) + track_overflow,
        "unresolvedLeafDrift": int(unresolved_leaf),
        "crossGenerationRoutes": int(cross_generation_routes),
        "crossings": int(_count_crossings(entities, unions)),
        "leafAnchored": int(leaf_anchored),
    }

    layout = {
        "version": str(genealogy.get("version") or LAYOUT_VERSION),
        "mode": genealogy.get("mode") or "kinship",
        "bandLabel": genealogy.get("bandLabel") or "代",
        "bandBadgePrefix": genealogy.get("bandBadgePrefix")
        or ("L" if (genealogy.get("mode") == "network") else "G"),
        "canvas": {
            "width": width,
            "height": height,
            "minZoom": 0.18,
            "maxZoom": 2.2,
            "defaultZoom": 1.0,
        },
        "generations": _generation_rows(
            genealogy,
            entities,
            min_generation,
            max_generation,
        ),
        "nodes": nodes,
        "unions": unions_layout,
        "metanarrativeEdges": meta_layout,
        "twinLinks": twin_layout,
        "jumps": jumps,
        "stats": stats,
    }
    return layout


def compile_file(data_path: str | os.PathLike[str], in_place: bool = True) -> dict[str, Any]:
    path = Path(data_path)
    with path.open("r", encoding="utf-8") as handle:
        dataset = json.load(handle)
    layout = compile_genealogy(dataset)
    if in_place:
        genealogy = dataset.get("genealogy")
        if not isinstance(genealogy, dict):
            raise ValueError("dataset.genealogy must be an object")
        genealogy["layout"] = layout
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary_name = tempfile.mkstemp(
            prefix=path.name + ".",
            suffix=".tmp",
            dir=str(path.parent),
            text=True,
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
                json.dump(dataset, handle, ensure_ascii=False, indent=2)
                handle.write("\n")
            os.replace(temporary_name, path)
        except Exception:
            try:
                os.unlink(temporary_name)
            except OSError:
                pass
            raise
    return layout


def _build_fixture_dataset() -> dict[str, Any]:
    """Eight-generation synthetic family covering all documented hard cases."""
    records = [
        ("oracle", "梅尔基亚德斯", 0, "prophet", "center", 0),
        ("ghost", "普鲁邓希奥·阿吉拉尔", 0, "prophet", "left", 1),
        ("founder", "何塞·阿尔卡蒂奥·布恩迪亚", 1, "arcadio", "center", 2),
        ("matriarch", "乌尔苏拉·伊瓜兰", 1, "matriarch", "center", 3),
        ("son_a", "奥雷里亚诺·布恩迪亚上校", 2, "aureliano", "center", 4),
        ("son_b", "何塞·阿尔卡蒂奥", 2, "arcadio", "center", 5),
        ("daughter", "阿玛兰妲", 2, "matriarch", "center", 6),
        ("adopted", "丽贝卡", 2, "outsider", "left", 7),
        ("peter", "皮埃特罗·克雷斯皮", 2, "outsider", "right", 8),
        ("pilar", "庇拉尔·特尔内拉", 2, "outsider", "left", 9),
        ("twin_a", "奥雷里亚诺第二式双生", 3, "aureliano", "center", 10),
        ("twin_b", "阿尔卡蒂奥第二式双生", 3, "arcadio", "center", 11),
        ("arc_line", "阿尔卡蒂奥", 3, "arcadio", "center", 12),
        ("lover_a", "侧翼情人甲", 3, "outsider", "left", 13),
        ("lover_b", "侧翼情人乙", 3, "outsider", "right", 14),
        ("g4a", "蕾梅黛丝·布恩迪亚", 4, "matriarch", "center", 15),
        ("g4b", "何塞·阿尔卡蒂奥第二", 4, "arcadio", "center", 16),
        ("g4leaf", "俏姑娘蕾梅黛丝", 4, "destiny_climax", "center", 17),
        ("inlaw", "费尔南达·德尔·卡皮奥", 4, "outsider", "right", 18),
        ("lover4", "佩特拉·科特斯", 4, "outsider", "left", 19),
        ("g5heir", "奥雷里亚诺·布恩迪亚", 5, "aureliano", "center", 20),
        ("g5mother", "阿玛兰妲·乌尔苏拉", 5, "matriarch", "center", 21),
        ("g5b", "梅梅", 5, "outsider", "center", 22),
        ("g5partner", "马乌里肖·巴比伦", 5, "outsider", "right", 23),
        ("g5other", "加斯通", 5, "outsider", "left", 24),
        ("g6mate", "奥雷里亚诺·巴比伦", 6, "aureliano", "center", 25),
        ("g6cousin", "何塞·阿尔卡蒂奥", 6, "arcadio", "center", 26),
        ("baby", "长猪尾巴的奥雷里亚诺", 7, "destiny_climax", "center", 27),
    ]
    characters: dict[str, Any] = {}
    overrides: dict[str, Any] = {}
    for entity_id, name, generation, track, flank, order in records:
        characters[entity_id] = {"id": entity_id, "name": name}
        override: dict[str, Any] = {
            "gender": "female" if track == "matriarch" else "male",
            "birthOrder": order,
            "microParents": {"father": "先代", "mother": "先代"},
            "apparentTrack": track,
            "soulTrack": track,
            "flankSide": flank,
            "totemSymbol": "测试信物",
            "epitaph": "测试命运",
            "signatureQuote": "",
        }
        if entity_id == "adopted":
            override["declaredGeneration"] = generation
        elif entity_id == "peter":
            # Generation comes from the declared spouse anchor and union.
            pass
        else:
            override["generation"] = generation
        overrides[entity_id] = override

    unions = {
        "u_g1": {
            "id": "u_g1",
            "generation": 1,
            "nature": "formal_marriage",
            "spouses": ["founder", "matriarch"],
            "children": ["son_a", "son_b", "daughter"],
            "label": "创世婚姻",
        },
        "u_adopt": {
            "id": "u_adopt",
            "generation": 2,
            "nature": "formal_marriage",
            "spouses": ["adopted", "peter"],
            "children": [],
            "label": "养女婚姻",
        },
        "u_g2a": {
            "id": "u_g2a",
            "generation": 2,
            "nature": "formal_marriage",
            "spouses": ["son_a", "g5other"],
            "children": [],
            "label": "",
        },
        "u_g2ill": {
            "id": "u_g2ill",
            "generation": 2,
            "nature": "illicit_liaison",
            "spouses": ["son_b", "pilar"],
            "children": ["arc_line"],
            "label": "私通",
        },
        "u_g2twins": {
            "id": "u_g2twins",
            "generation": 2,
            "nature": "incestuous_passion",
            "spouses": ["son_a", "pilar"],
            "children": ["twin_a", "twin_b"],
            "label": "私生双生",
        },
        "u_g3a": {
            "id": "u_g3a",
            "generation": 3,
            "nature": "illicit_liaison",
            "spouses": ["twin_a", "lover_a"],
            "children": ["g4a", "g4leaf"],
            "label": "侧翼私情",
        },
        "u_g3b": {
            "id": "u_g3b",
            "generation": 3,
            "nature": "illicit_liaison",
            "spouses": ["twin_b", "lover_b"],
            "children": ["g4b"],
            "label": "侧翼私情",
        },
        "u_g4a": {
            "id": "u_g4a",
            "generation": 4,
            "nature": "formal_marriage",
            "spouses": ["g4a", "inlaw"],
            "children": ["g5heir"],
            "label": "正妻",
        },
        "u_g4b": {
            "id": "u_g4b",
            "generation": 4,
            "nature": "illicit_liaison",
            "spouses": ["g4b", "lover4"],
            "children": ["g5b"],
            "label": "情妇",
        },
        "u_g5a": {
            "id": "u_g5a",
            "generation": 5,
            "nature": "formal_marriage",
            "spouses": ["g5mother", "g5partner"],
            "children": ["g6mate"],
            "label": "跨代前史",
        },
        "u_g5b": {
            "id": "u_g5b",
            "generation": 5,
            "nature": "formal_marriage",
            "spouses": ["g5heir", "g5other"],
            "children": ["g6cousin"],
            "label": "旁支",
        },
        "u_g6cross": {
            "id": "u_g6cross",
            "generation": 6,
            "nature": "incestuous_passion",
            "spouses": ["g5b", "g6mate"],
            "children": ["baby"],
            "label": "跨代结合",
        },
    }
    genealogy = {
        "version": "3.2",
        "dualTrackSystem": "custom",
        "generations": [{"index": index, "label": f"第{index}代"} for index in range(8)],
        "unions": unions,
        "metanarrativeEdges": [
            {
                "id": "edge_ouroboros",
                "source": "baby",
                "target": "u_g1",
                "type": "curse_ouroboros_loop",
                "narrativeMeaning": "末代回到创世原罪。",
            },
            {
                "id": "edge_prophecy",
                "source": "oracle",
                "target": "g6mate",
                "type": "prophecy_oracle",
                "narrativeMeaning": "羊皮卷预言。",
            },
            {
                "id": "edge_ghost",
                "source": "ghost",
                "target": "founder",
                "type": "fatal_duel_ghost",
                "narrativeMeaning": "死者羁绊。",
            },
        ],
        "twinLinks": [
            {"id": "twin_g3", "a": "twin_a", "b": "twin_b", "label": "双生错名"}
        ],
        "characterOverrides": overrides,
        "disambiguationHub": [],
    }
    return {"characters": characters, "genealogy": genealogy}


def _print_layout_summary(layout: dict[str, Any], issues: list[str]) -> None:
    nodes = layout["nodes"]
    unions = layout["unions"]
    row_counts: dict[int, int] = {}
    for node in nodes.values():
        row_counts[node["generation"]] = row_counts.get(node["generation"], 0) + 1
    bus_tracks = {"0": 0, "1": 0, "2": 0, "3": 0}
    for item in unions.values():
        if item["dropPaths"]:
            bus_tracks[str(item["subTrack"])] += 1
    print(f"layout: {len(nodes)} cards, {len(unions)} unions, {len(layout['generations'])} generations")
    print("cards per generation: " + ", ".join(f"G{key}={value}" for key, value in sorted(row_counts.items())))
    print("buses per subtrack: " + ", ".join(f"T{key}={value}" for key, value in bus_tracks.items()))
    print("stats: " + json.dumps(layout["stats"], ensure_ascii=False, sort_keys=True))
    print(
        f"canvas: {layout['canvas']['width']}x{layout['canvas']['height']}, "
        f"jumps: {len(layout['jumps'])}"
    )
    if issues:
        print(f"verify_layout: {len(issues)} issue(s)")
        for issue in issues:
            print(f"- {issue}")
    else:
        print("verify_layout: PASS (0 issues)")


def _self_test() -> int:
    dataset = _build_fixture_dataset()
    layout = compile_genealogy(dataset)
    issues = verify_layout(dataset, layout)
    _print_layout_summary(layout, issues)
    return 0 if not issues else 1


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", help="story_data.json to compile and verify")
    parser.add_argument("--no-write", action="store_true", help="compile without updating genealogy.layout")
    args = parser.parse_args(argv)

    if not args.data:
        return _self_test()

    path = Path(args.data)
    with path.open("r", encoding="utf-8") as handle:
        dataset = json.load(handle)
    if args.no_write:
        layout = compile_genealogy(dataset)
    else:
        layout = compile_file(path, in_place=True)
        dataset = json.loads(path.read_text(encoding="utf-8"))
    issues = verify_layout(dataset, layout)
    _print_layout_summary(layout, issues)
    return 0 if not issues else 1


if __name__ == "__main__":
    raise SystemExit(main())
