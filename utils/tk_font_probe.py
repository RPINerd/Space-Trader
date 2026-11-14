"""Probe Tk's visibility and resolution of the game's bundled fonts."""

import sys
import tkinter as tk
import tkinter.font as tkfont
from pathlib import Path

FONT_DIR = Path(__file__).resolve().parent.parent / "assets" / "fonts"
FONT_FILES = {
    "PalmPilot.ttf": "Palm Pilot",
    "PalmPilotBold.ttf": "Palm Pilot",
    "PalmPilotLarge.ttf": "Palm Pilot Large",
    "PalmPilotLargeBold.ttf": "Palm Pilot Large",
}


def main() -> None:
    """Print Tk runtime details and the font families it can resolve."""
    root = tk.Tk()
    root.withdraw()
    families = set(tkfont.families(root=root))

    print(f"Python: {sys.version.split()[0]} ({sys.executable})")
    print(f"Tcl/Tk: {root.tk.call('info', 'patchlevel')} / {tk.TkVersion}")
    print(f"Tk scaling: {root.tk.call('tk', 'scaling')}")
    print(f"Workspace fonts: {FONT_DIR}")
    print(f"Visible Palm families: {sorted(name for name in families if 'palm' in name.lower())}")

    for filename, family in FONT_FILES.items():
        font_path = FONT_DIR / filename
        font = tkfont.Font(root=root, family=family, size=-84)
        resolved = font.actual()
        print(
            f"{filename}: file_exists={font_path.is_file()}, "
            f"family={family!r}, family_visible={family in families}, "
            f"resolved_family={resolved['family']!r}, "
            f"resolved_size={resolved['size']}, "
            f"linespace={font.metrics('linespace')}"
        )

    root.destroy()


if __name__ == "__main__":
    main()
