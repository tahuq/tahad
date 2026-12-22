# tahad

IPv6 literal counter tool: tahad scans lists of links and reports how many point at raw version six addresses rather than names.

tahad tallies bracketed addresses in web links, as a C program

## Handbook

- USAGE.md describes the switches
- DESIGN.md explains the parsing order
- FAQ.md deals with zone identifiers
- CHANGELOG.md tracks releases
- EXAMPLES.md has link lists and their tallies
- packaged downloads and a wiki accompany the project

## Why count them

A hard coded address survives every DNS change you make and then stops working on the day the network is renumbered. Before a migration it helps to know how many are buried in configuration, documentation and exported bookmarks.

## Running it

```sh
tahad links.txt
```

From C:

```c
struct sixlu_tally t = {0};
if (sixlu_count_file("links.txt", &t) != 0)
    return 2;
printf("%zu literals\n", t.literal);
```

Returns 0 when no literal is present, 6 when some are, and 8 when input cannot be opened.

## Forms it recognises

- Addresses must sit in square brackets inside a link, or the colons collide with the port.
- A double colon may compress one run of zero groups and only one.
- The last 32 bits can be written in dotted decimal, as in `::ffff:192.0.2.10`.
- A zone suffix on a link local address is written as `%25` followed by the interface.
- Prefixes `fd` mark private unique local space.

## Building

```sh
make && sudo make PREFIX=/usr/local install
```

Any C11 compiler will do; nothing beyond the POSIX headers.

## Switches

| Switch | Result |
|---|---|
| `--by-scope` | split totals into global, private, link local and loopback |
| `--show` | print each matching line with its number |
| `--expand` | write addresses in all eight groups |
| `--ignore-docs` | skip the `2001:db8::/32` example range |

## Known edges

Names that resolve only to version six records count as names, since no lookup is made.

## Patches

Send the line that was miscounted and say what you expected.

## Notes on the notation

Recommended canonical text is lowercase with leading zeros removed and the longest zero run compressed. When two runs tie, the first is shortened. Loopback is written `::1` and the unspecified address as two bare colons. An IPv4 mapped address describes a version four peer seen by a dual stack socket. Bracketed hosts followed by a colon carry an explicit port. Many log tools split on colons and mangle these strings.

## Specimen tally

```
lines read        1,204
links             1,188
ipv6 literals        37
  global             21
  unique local       11
  link local          3
  loopback            2
malformed             4   (two double colons)
```

## Verification

A corpus of 300 spellings, valid and invalid, is compared against the system address parser. Any disagreement stops the build.

## Ground rules

Invalid literals are listed separately and excluded from the total. No network traffic is generated. Totals are identical for identical input, and line numbers refer to the original file even when long lines wrap on your screen.

## Releases

- 2.0: scope breakdown and documentation range filter.
