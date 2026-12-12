---
name: regex-patterns
description: Write, explain, test and debug regular expressions across engines (JavaScript, Python re, PCRE/PHP, Java, .NET, Go RE2, grep/sed/awk POSIX), covering character classes, quantifiers and greedy vs. lazy matching, anchors and word boundaries, groups, named captures and backreferences, lookahead and lookbehind, flags (multiline, dotall, unicode, case-insensitive), escaping, common patterns (emails, URLs, dates, IPs, log lines), performance and catastrophic backtracking (ReDoS), when not to use regex (HTML, JSON, complex parsing), and replacement syntax. Use when someone needs a regex written or explained, a pattern isn't matching, a find-and-replace across files, or extracting data from text or logs.
---

# Regex Patterns

## 1. Context

Engine and language (features differ: Go and RE2 lack lookarounds and backreferences; JavaScript lookbehind needs modern engines; POSIX grep/sed use BRE/ERE unless `grep -P`/`sed -E`), sample inputs that should and should not match, whether the match is the whole string or a substring, and what to capture or replace.

## 2. Building a regex

1. Collect positive and negative examples (edge cases: empty strings, extra spaces, unicode, line breaks).
2. Start specific, generalize carefully.
3. Anchor when validating whole strings (`^…$`, or `\A…\z` in PCRE/Ruby/Java/.NET; in Python `$` can match before a trailing newline, so use `re.fullmatch` or `\A…\Z`: Python's `\Z` is the absolute end, unlike other engines, and `\z` exists only from 3.14).
4. Test with examples in the target engine (regex101 supports PCRE, JavaScript, Python, Java, .NET, Go flavours).
5. Explain the final pattern piece by piece; use verbose mode (`re.X`, `(?x)`) for complex patterns.

## 3. Essentials

- Classes: `[abc]`, `[^abc]`, `[a-z]`, `\d` (in some engines Unicode digits, not just 0–9), `\w`, `\s`, `.` (not newline unless dotall).
- Quantifiers: `*`, `+`, `?`, `{n}`, `{n,m}`; lazy versions `*?`, `+?`; possessive/atomic groups in some engines to prevent backtracking.
- Anchors: `^`, `$` (line-based with multiline flag), `\b` word boundary.
- Groups: `(…)` capture, `(?:…)` non-capture, named `(?<year>\d{4})` (Python's `re` requires `(?P<year>…)` and backreference `(?P=year)`), backreference `\1` or `\k<year>`.
- Lookarounds: `(?=…)`, `(?!…)`, `(?<=…)`, `(?<!…)` (lookbehind length limits in some engines).
- Escape metacharacters `. * + ? ( ) [ ] { } | \ ^ $` with `\`; in code strings, use raw strings (Python `r"…"`) or double the backslashes.

## 4. Common patterns (pragmatic, not exhaustive)

| Need | Pattern | Notes |
|---|---|---|
| Integer | `^-?\d+$` | |
| Decimal | `^-?\d+(?:\.\d+)?$` | |
| ISO date | `^\d{4}-(0[1-9]\|1[0-2])-(0[1-9]\|[12]\d\|3[01])$` | Doesn't check month lengths; validate with a date parser |
| Email (practical) | `^[^\s@]+@[^\s@]+\.[^\s@]+$` | True validation = sending a confirmation email |
| IPv4 | `^((25[0-5]\|2[0-4]\d\|1\d\d\|[1-9]?\d)\.){3}(25[0-5]\|2[0-4]\d\|1\d\d\|[1-9]?\d)$` | Or use an IP library |
| Hex colour | `^#(?:[0-9a-fA-F]{3,4}\|[0-9a-fA-F]{6}\|[0-9a-fA-F]{8})$` | Includes CSS alpha forms |
| Log line | `^(?<ts>\S+ \S+) (?<level>[A-Z]+) (?<msg>.*)$` | Python: `(?P<ts>…)`; adapt to the format |
(Backslash-escaped pipes in this table are only for Markdown; the real patterns use `|`.)

## 5. Replacement syntax

JavaScript `$1`/`$<name>`, Python `\1`/`\g<name>`, .NET `$1`/`${name}`, Java and PHP `$1`/`${name}`, Go `${1}` (`$1x` is read as a group named "1x"), sed `\1` (with `-E` for ERE). For multi-file replacements, preview matches first (`rg 'pattern'`), then apply (`sed -i`/`perl -pi -e`, or editor search-and-replace), and use version control.

## 6. Performance and ReDoS

Nested quantifiers like `(a+)+`, `(.*)*`, or overlapping alternatives `(a|a)*` can cause catastrophic backtracking on non-matching inputs, a denial-of-service risk for user-supplied strings. Avoid nested unbounded quantifiers, make alternatives mutually exclusive, use specific classes instead of `.*`, add length limits, use atomic groups/possessive quantifiers where supported, or use linear-time engines (RE2, Rust regex, Go).

## 7. When not to use regex

HTML/XML (use a parser), JSON/YAML (use a parser), CSV with quoted fields (CSV library), nested structures, full email/URL validation (use libraries), dates (parse them). Regex is great for tokenizing, simple validation, extraction and search.

## Output

The pattern for the specified engine, a piece-by-piece explanation, test cases (matching and non-matching), code showing how to use it (match/extract/replace), and warnings about edge cases, performance and better alternatives.
