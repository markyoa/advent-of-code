import sys


def read_input():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8-sig") as f:
            return f.read().strip()
    return sys.stdin.read().lstrip("﻿").strip()
