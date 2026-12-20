#!/usr/bin/env python3
"""Copy the Toshy customizations in this folder into the installed Toshy config.

Each <name>.py here replaces the section of toshy_config.py between the
"SLICE_MARK_START: <name>" and "SLICE_MARK_END: <name>" markers. Toshy keeps
those sections when it is upgraded. The old config is backed up first.
"""
import re
import shutil
import sys
import time
from pathlib import Path

SLICES = ["user_custom_modmaps", "user_apps"]

here = Path(__file__).resolve().parent
config = Path.home() / ".config/toshy/toshy_config.py"

if not config.is_file():
    sys.exit(f"toshy: {config} not found; install Toshy first")

old = new = config.read_text()
for name in SLICES:
    body = (here / f"{name}.py").read_text().strip("\n")
    pattern = re.compile(
        rf"(^###  SLICE_MARK_START: {name}  ###[^\n]*\n)(.*?)(^###  SLICE_MARK_END: {name}  ###)",
        re.S | re.M,
    )
    new, count = pattern.subn(lambda m: f"{m[1]}\n{body}\n\n{m[3]}", new)
    if count != 1:
        sys.exit(f"toshy: expected one '{name}' section in {config}, found {count}; nothing changed")

if new == old:
    print("toshy: customizations already up to date")
    sys.exit()

compile(new, str(config), "exec")  # refuse to write a config that doesn't parse
backup = config.with_name(f"{config.name}.bak-{time.strftime('%Y%m%d-%H%M%S')}")
shutil.copy2(config, backup)
config.write_text(new)
print(f"toshy: customizations applied (previous config: {backup})")
