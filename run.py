
#!/usr/bin/env python3

import sys
import logging
from pathlib import Path

USAGE = "usage: python run.py -d DAY [-y YEAR] [-i INPUT] [--debug]"

args = sys.argv[1:]

# Handle --debug flag
debug_enabled = "--debug" in args
args = [arg for arg in args if arg != "--debug"]

if len(args) % 2 or "-d" not in args[::2]:
    sys.exit(USAGE)

opts = dict(zip(args[::2], args[1::2]))

year = opts.get("-y", "2026")
day = opts["-d"].zfill(2)

# Day root folder
folder = Path(year) / day

# Python script can be inside py/
script_folder = folder / "py" if (folder / "py").is_dir() else folder

script = script_folder / "{}.py".format(day)

# Input always stays in the day root folder
input_file = opts.get("-i", str(folder / "input"))

# Configure logging
log_file = folder / "output.log"

logging.basicConfig(
    level=logging.DEBUG if debug_enabled else logging.INFO,
    format="%(asctime)s %(levelname)s:%(name)s:%(message)s",
    handlers=[
        logging.FileHandler(str(log_file), mode="w", encoding="utf-8")
    ]
)

sys.argv = [str(script), input_file]

with open(script, encoding="utf-8") as f:
    code = compile(f.read(), str(script), "exec")

exec(code, {"__name__": "__main__", "__file__": str(script)})
