"""Responsive presentation contract for the Noveam social workspaces."""
LAYOUTS = {
    "mobile": {"columns": 1, "navigation": "bottom", "sidebar": False,
               "max_width": 600, "gutter": 12, "card_columns": 1},
    "tablet": {"columns": 2, "navigation": "top", "sidebar": False,
               "max_width": 1180, "gutter": 20, "card_columns": 2},
    "desktop": {"columns": 3, "navigation": "top", "sidebar": True,
                "max_width": 1180, "gutter": 20, "card_columns": 3}
}


def get_layout(device: str = "desktop"):
    selected = device if device in LAYOUTS else "desktop"
    return {"device": selected, "layout": dict(LAYOUTS[selected]),
            "interaction": {"minimum_target": 44, "visible_focus": True,
                            "respect_reduced_motion": True},
            "directory": {"page_size": 24, "search_max_length": 200,
                          "states": ["loading", "ready", "empty", "error"]}}
