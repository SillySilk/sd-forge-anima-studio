"""Spatial-composition prop library + thematic presets. Ported verbatim from
anima_spatial_composition_stage_builder.html:231-309. The `icon`/`w`/`h`/`color`
fields are retained for a possible later visual pass. Stdlib data only."""

PROP_LIBRARY = {
    "sofa": {"name": "Seating Unit", "tag": "sofa", "desc": "a large, multi-person seating unit with a horizontal base and vertical back support", "icon": "rect", "w": 30, "h": 15, "color": "#f59e0b"},
    "table": {"name": "Flat Surface", "tag": "table", "desc": "a solid, elevated flat surface used for placement", "icon": "rect", "w": 20, "h": 12, "color": "#3b82f6"},
    "shelving": {"name": "Shelving Unit", "tag": "bookshelf", "desc": "a tall vertical architectural structure containing multiple horizontal tiers", "icon": "rect", "w": 25, "h": 8, "color": "#8b5cf6"},
    "bed": {"name": "Sleeping Platform", "tag": "bed", "desc": "a wide horizontal platform designed for reclining", "icon": "rect", "w": 25, "h": 35, "color": "#ec4899"},
    "window": {"name": "Aperture / Window", "tag": "window", "desc": "a structural opening in the vertical plane allowing exterior light", "icon": "line", "w": 20, "h": 2, "color": "#06b6d4"},
    "door": {"name": "Passageway", "tag": "door", "desc": "a vertical architectural threshold for entry and exit", "icon": "line", "w": 15, "h": 3, "color": "#d946ef"},
    "pillar": {"name": "Support Pillar", "tag": "pillar", "desc": "a thick, load-bearing vertical column", "icon": "circle", "w": 8, "h": 8, "color": "#64748b"},
    "stairs": {"name": "Elevation Steps", "tag": "stairs", "desc": "a sequential series of elevated horizontal planes", "icon": "rect", "w": 15, "h": 25, "color": "#94a3b8"},
    "tree": {"name": "Branching Foliage", "tag": "tree", "desc": "a massive organic structure with a thick vertical trunk and sprawling canopy", "icon": "circle", "w": 25, "h": 25, "color": "#10b981"},
    "plant": {"name": "Potted Flora", "tag": "potted plant", "desc": "a contained organic plant with natural leaf formations", "icon": "circle", "w": 8, "h": 8, "color": "#34d399"},
    "rock": {"name": "Geological Formation", "tag": "rock", "desc": "a massive, solid, uneven geological formation", "icon": "poly", "w": 20, "h": 15, "color": "#71717a"},
    "water": {"name": "Pool of Liquid", "tag": "water", "desc": "a static, reflective horizontal surface of fluid", "icon": "poly", "w": 35, "h": 20, "color": "#0ea5e9"},
    "lamp": {"name": "Illumination Source", "tag": "lamp", "desc": "a localized structure emitting artificial light", "icon": "circle", "w": 6, "h": 6, "color": "#fcd34d"},
    "books": {"name": "Stacked Tomes", "tag": "books", "desc": "a cluster of bound rectangular objects", "icon": "rect", "w": 8, "h": 8, "color": "#f87171"},
    "debris": {"name": "Scattered Debris", "tag": "debris", "desc": "irregular, scattered detritus breaking the flat ground plane", "icon": "poly", "w": 15, "h": 15, "color": "#a1a1aa"},
    "vehicle": {"name": "Mechanical Transport", "tag": "vehicle", "desc": "a large, rigid mechanical volume resting on the ground", "icon": "rect", "w": 30, "h": 40, "color": "#ef4444"},
}

# Each preset prop: id -> PROP_LIBRARY key; z in {front, mid, back}; x in {left, center, right}.
PRESETS = {
    "indoor": {
        "living_area": {"name": "Domestic Seating", "props": [
            {"id": "sofa", "z": "mid", "x": "center"},
            {"id": "table", "z": "front", "x": "center"},
            {"id": "window", "z": "back", "x": "center"},
            {"id": "plant", "z": "mid", "x": "left"},
        ]},
        "office": {"name": "Work/Office Volume", "props": [
            {"id": "table", "z": "mid", "x": "center"},
            {"id": "shelving", "z": "back", "x": "left"},
            {"id": "door", "z": "back", "x": "right"},
            {"id": "books", "z": "mid", "x": "center"},
        ]},
        "hallway": {"name": "Linear Corridor", "props": [
            {"id": "door", "z": "back", "x": "center"},
            {"id": "pillar", "z": "mid", "x": "left"},
            {"id": "pillar", "z": "mid", "x": "right"},
            {"id": "lamp", "z": "front", "x": "left"},
        ]},
    },
    "outdoor": {
        "forest": {"name": "Organic Wilderness", "props": [
            {"id": "tree", "z": "mid", "x": "left"},
            {"id": "tree", "z": "back", "x": "right"},
            {"id": "rock", "z": "front", "x": "right"},
            {"id": "debris", "z": "front", "x": "left"},
        ]},
        "urban": {"name": "Urban Infrastructure", "props": [
            {"id": "pillar", "z": "back", "x": "left"},
            {"id": "vehicle", "z": "mid", "x": "right"},
            {"id": "debris", "z": "front", "x": "center"},
            {"id": "lamp", "z": "mid", "x": "left"},
        ]},
        "waterfront": {"name": "Shoreline / Waterfront", "props": [
            {"id": "water", "z": "back", "x": "center"},
            {"id": "rock", "z": "mid", "x": "left"},
            {"id": "tree", "z": "mid", "x": "right"},
        ]},
    },
}
