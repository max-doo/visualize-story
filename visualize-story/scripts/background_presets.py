# -*- coding: utf-8 -*-
"""Shared background preset registry for storyline builds."""

DEFAULT_BACKGROUND_PRESET = "cosmic"

BACKGROUND_PRESETS = {
    "cosmic": {
        "id": 1,
        "label": "深空冷峻",
        "description": "冷黑深空、冰蓝流体星云与升腾量子星尘",
        "cBase": [0.010, 0.013, 0.020],
        "cMid": [0.030, 0.060, 0.140],
        "cHigh": [0.120, 0.220, 0.380],
        "cHaze": [0.020, 0.050, 0.090],
        "particle": "stardust",
        "particleSpeed": [0.35, 1.10],
    },
    "noir": {
        "id": 2,
        "label": "工业碎雪",
        "description": "钢青暮色、铁轨暗金余辉与升腾碎雪烟尘",
        "cBase": [0.010, 0.012, 0.016],
        "cMid": [0.030, 0.060, 0.100],
        "cHigh": [0.180, 0.110, 0.040],
        "cHaze": [0.020, 0.030, 0.050],
        "particle": "snow",
        "particleSpeed": [0.45, 1.35],
    },
    "redemption": {
        "id": 3,
        "label": "破晓雨汽",
        "description": "风暴暗蓝、破晓蔚蓝与逆流升腾雨汽",
        "cBase": [0.010, 0.011, 0.016],
        "cMid": [0.030, 0.040, 0.110],
        "cHigh": [0.120, 0.180, 0.350],
        "cHaze": [0.040, 0.030, 0.080],
        "particle": "vapor",
        "particleSpeed": [0.30, 1.05],
    },
    "legend": {
        "id": 4,
        "label": "残阳烽烟",
        "description": "深赤残阳、青铜熔金与盘旋升空古战尘埃",
        "cBase": [0.012, 0.008, 0.010],
        "cMid": [0.120, 0.030, 0.040],
        "cHigh": [0.280, 0.140, 0.040],
        "cHaze": [0.040, 0.020, 0.030],
        "particle": "bronze",
        "particleSpeed": [0.40, 1.30],
    },
}

VALID_BACKGROUND_PRESETS = tuple(BACKGROUND_PRESETS)


def resolve_background_preset(dataset, override=None):
    """Return the preset key declared by a story, falling back to the default."""
    if override:
        return override
    background = dataset.get("background") if isinstance(dataset, dict) else None
    if isinstance(background, dict) and background.get("preset"):
        return background["preset"]
    return DEFAULT_BACKGROUND_PRESET


def runtime_preset_payload():
    """Serializable payload embedded into each generated standalone page."""
    return {
        "default": DEFAULT_BACKGROUND_PRESET,
        "presets": BACKGROUND_PRESETS,
    }
