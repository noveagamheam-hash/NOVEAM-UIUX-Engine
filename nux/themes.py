"""Noveam workspace colors, consistent with the frontend social surfaces."""
THEMES = {
    "light": {"background": "#f3f5f9", "surface": "#ffffff", "text": "#182b49",
              "primary": "#384fc1", "muted": "#63728a", "border": "#e1e7f0", "soft": "#eef0ff"},
    "dark": {"background": "#101827", "surface": "#19263b", "text": "#edf2ff",
             "primary": "#a8b7ff", "muted": "#b8c5da", "border": "#354761", "soft": "#2a3557"}
}


def get_theme(name="light"):
    selected = name if name in THEMES else "light"
    return {"name": selected, "tokens": dict(THEMES[selected])}
