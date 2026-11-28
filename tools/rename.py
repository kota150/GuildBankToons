#!/usr/bin/env python3
"""Renames the addon everywhere players and officers see its name, and nowhere else.

    python3 tools/rename.py "New Name"            # show what would change
    python3 tools/rename.py "New Name" --apply    # change it

What changes: the TOC titles, the name the addon shows in game (GV.NAME), the companion's and installer's display
name (APP_NAME, Start menu folder, Settings > Apps entry), the Windows setup and zip file names, and the README,
CurseForge page and companion README. What stays (see docs/RENAMING.md for why): the GuildBankToons folder and
SavedVariables, the GBTOONS message prefix, /gbt, the broker name, the companion's install folder, service and
registry IDs, the sync file and the GBT1: invite codes. The CHANGELOG keeps its history; the script prints a line to
add.
"""

import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CURRENT_LINE = re.compile(r"^GV\.NAME='([^']*)'", re.M)

FILES = [
    "GuildBankToons.toc", "GuildBankToons_Forever.toc", "GuildBankToons_Vanilla.toc", "GuildBankToons_Mainline.toc",
    "GuildBankToons.lua", "README.md", "CURSEFORGE.md", "docs/TESTING.md",
    "companion/guildbanktoons_discord.py", "companion/install.py", "companion/README.txt",
    "companion/Install on Windows.bat", "companion/Install on Mac.command", "companion/install-linux.sh",
    ".github/workflows/release.yml", ".github/workflows/companion-windows.yml",
]


def squash(name):
    """'Un-Ninja Bank' -> 'UnNinjaBank', for file names like UnNinjaBank-Companion.zip."""
    return re.sub(r"[^A-Za-z0-9]", "", name)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    apply = "--apply" in sys.argv
    if len(args) != 1 or not args[0].strip():
        sys.exit(__doc__)
    new = args[0].strip()
    if re.search(r"[\"'\\|]", new):
        sys.exit("Keep quotes, backslashes and | out of the name; they'd break the Lua, TOC or Python strings.")
    lua = open(os.path.join(ROOT, "GuildBankToons.lua"), encoding="utf-8").read()
    found = CURRENT_LINE.search(lua)
    if not found:
        sys.exit("Couldn't find GV.NAME='...' in GuildBankToons.lua.")
    old = found.group(1)
    if old == new:
        sys.exit(f"It's already called {old}.")
    swaps = [(old, new), (squash(old), squash(new))]
    total = 0
    for rel in FILES:
        path = os.path.join(ROOT, rel)
        if not os.path.exists(path):
            continue
        with open(path, encoding="utf-8", newline="") as f:
            text = f.read()
        changed = text
        for a, b in swaps:
            changed = changed.replace(a, b)
        n = sum(text.count(a) for a, _ in swaps)
        if n:
            total += n
            print(f"{rel}: {n}")
            if apply:
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(changed)
    print(f"\n{total} changes {'made' if apply else 'to make (run again with --apply)'}: {old} -> {new}")
    print("\nStill to do by hand:")
    print(f"- CHANGELOG.md: add under the next version: \"Renamed to {new} (formerly {old}). Settings and installs carry over.\"")
    print(f"- README.md and CURSEFORGE.md: add \"(formerly {old})\" near the top so people searching the old name find it.")
    print("- CurseForge: project settings > rename the project, update the description from CURSEFORGE.md, and the logo.")
    print("- Discord: rename the webhooks' display name if they use the old one.")
    print("- Tell the guild; nobody has to reinstall anything.")


if __name__ == "__main__":
    main()
