"""Glob expand checks for file paths (python, single file, no dependencies)"""
import sys

import fnmatch
import unicodedata

RESERVED = {"CON", "PRN", "AUX", "NUL"}
RESERVED |= {f"COM{n}" for n in range(1, 10)} | {f"LPT{n}" for n in range(1, 10)}


def is_pattern(item):
    return any(ch in item for ch in "*?[")


def check(items):
    findings = []
    literal = [item for item in items if not is_pattern(item)]
    seen = {}
    for idx, item in enumerate(items, 1):
        if is_pattern(item):
            if not any(fnmatch.fnmatchcase(other, item) for other in literal):
                findings.append((idx, item, "glob", "pattern matches nothing else in the list"))
            continue
        if "/" in item and "\\" in item:
            findings.append((idx, item, "slashes", "mixes / and \\ separators"))
        parts = item.replace("\\", "/").split("/")
        for part in parts:
            if part.split(".")[0].upper() in RESERVED:
                findings.append((idx, item, "reserved", f"{part} is a reserved name on Windows"))
        key = unicodedata.normalize("NFC", "/".join(parts)).casefold()
        if key in seen and seen[key][1] != item:
            findings.append((idx, item, "collision", f"same file as path {seen[key][0]} on a case-insensitive or normalising file system"))
        else:
            seen.setdefault(key, (idx, item))
    return findings


def read_items(text: str) -> list[str]:
    items = []
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith(('#',)):
            items.append(line)
    return items


def run(args: list[str]) -> int:
    path = None
    from_stdin = False
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ("--from-stdin", "-"):
            from_stdin = True
        elif arg.startswith("-"):
            print(f"tahad: unknown option {arg}", file=sys.stderr)
            return 2
        else:
            path = arg
        i += 1
    try:
        if from_stdin:
            text = sys.stdin.read()
        elif path is not None:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
        else:
            print("tahad: give a file or --from-stdin", file=sys.stderr)
            return 2
    except (OSError, UnicodeDecodeError) as exc:
        print(f"tahad: cannot read input: {exc}", file=sys.stderr)
        return 2
    items = read_items(text)
    findings = check(items)
    findings.sort(key=lambda f: (f[0], f[2]))
    if findings:
        for idx, value, kind, message in findings:
            print(f"tahad: path {idx}: [{kind}] {message} ({value})")
    else:
        print(f"tahad: {len(items)} paths ok")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
