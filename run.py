#!/usr/bin/env python3

import sys

USAGE = "usage: python run.py -d DAY [-y YEAR] [-i INPUT]"

args = sys.argv[1:]
if len(args) % 2 or "-d" not in args[::2]:
    sys.exit(USAGE)
opts = dict(zip(args[::2], args[1::2]))

year = opts.get("-y", "2026")
day = opts["-d"].zfill(2)
folder = f"{year}/{day}"
script = f"{folder}/{day}.py"

sys.argv = [script, opts.get("-i", f"{folder}/input")]
with open(script, encoding="utf-8") as f:
    code = compile(f.read(), script, "exec")
exec(code, {"__name__": "__main__", "__file__": script})
