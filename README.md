# tahad

Use tahad when you want glob expand on file paths to fail loudly in CI instead of quietly in production.

Glob expand checks for file paths (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/tahuq/tahad/releases)
- [Wiki](https://github.com/tahuq/tahad/wiki)

## Quick start

```sh
python -m tahad sample.path
```

From code:

```python
from main import run

code = run(["--stop", "sample.path"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## The problem

What goes wrong in practice: reserved names like CON and NUL cannot be files on Windows; and separately, path length limits differ between systems and APIs.

## Setup

```sh
pip install git+https://github.com/tahuq/tahad
```

Zero dependencies; requires Python 3.10 or newer.

## Checks

- Windows accepts both slashes but some APIs only one.
- Symlinks can make two different paths point to one file.
- Unicode file names may be stored in NFC or NFD depending on the OS.
- Case-insensitive file systems make Readme.md and README.md collide.

## Command-line options

| Option | Effect |
|---|---|
| `--json` | emit a JSON array of findings |
| `--from-stdin` | take input on standard input |
| `--no-output` | only the exit status matters |
| `--first N` | check only the first N paths |
| `--stop` | halt after the first failing check |

## Not supported

Pathological inputs may be slow; correctness wins.

## Common questions

**Large inputs?**
It reads paths incrementally, so memory use stays low.

**Does it touch the original file paths?**
Never. Fixes, if requested, go to a new file.

**Same input, same output?**
Yes, byte for byte.


## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

Reserved names like CON and NUL cannot be files on Windows. Path length limits differ between systems and APIs. Windows accepts both slashes but some APIs only one. Symlinks can make two different paths point to one file. Unicode file names may be stored in NFC or NFD depending on the OS. Case-insensitive file systems make Readme.md and README.md collide.

## Example run

```
[FIXABLE] tahad path=1 reserved names like CON and NUL cannot be files on Windows
[WARN] tahad path=2 path length limits differ between systems and APIs
[WARN] tahad path=3 Windows accepts both slashes but some APIs only one
[OK] tahad path=4 symlinks can make two different paths point to one file
[FIXABLE] tahad path=5 Unicode file names may be stored in NFC or NFD depending on 
[FIXABLE] tahad path=6 case-insensitive file systems make Readme.md and README.md c
[FIXABLE] tahad path=7 reserved names like CON and NUL cannot be files on Windows
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Unclear input is flagged rather than interpreted. Everything is a command-line option. Fails closed; options open it up.

## Releases

- 0.1.0 published as a GitHub release.
