---
name: web-reference-sources
description: >
  Rules for copying web or GitHub documents into a skill's references/ folder and
  recording their origin in a SOURCES.json manifest. Use when adding, updating,
  checking, or removing a reference file that was copied from the web. Do not use
  for notes you write yourself or for editing SKILL.md files.
metadata:
  version: "0.1.0"
  tags:
    - common
    - provenance
    - references
---

# Web Reference Sources

Every file copied from the web into a `references/` folder gets an entry in a `SOURCES.json` file in that same folder. The copy stays identical to upstream. The manifest records where it came from and lets anyone detect drift or accidental edits.

## Rules

1. **One `SOURCES.json` per `references/` folder**, next to the copied files.
2. **One entry per copied file**, keyed by the local file name.
3. **Never edit a copied file by hand.** Put your own notes in a separate file that is not listed in `SOURCES.json`, or in `SKILL.md`.
4. **Use raw URLs** (`raw.githubusercontent.com/...`), not HTML viewer pages (`github.com/.../blob/...`).
5. **Keep entries sorted by file name** so diffs stay small and deterministic.
6. **Commit the file and its manifest entry together.**
7. When a copied file is deleted, remove its entry in the same commit.

## Entry format

```json
{
  "example-doc.md": {
    "url": "https://raw.githubusercontent.com/<owner>/<repo>/<branch>/<path>/example-doc.md",
    "commit": "<full-40-char-commit-sha>",
    "sha256": "<sha256-hex-digest>",
    "fetched": "YYYY-MM-DD"
  }
}
```

| Field | Meaning |
|---|---|
| `url` | Raw URL of the upstream file. |
| `commit` | SHA of the last upstream commit that changed that file when copied. For a non-GitHub source, use the page's version or last-modified date, or `null`. |
| `sha256` | SHA-256 hash of the local copy. A mismatch means someone edited the copy or the file is corrupt. |
| `fetched` | Date of the copy, `YYYY-MM-DD`. |

## Add a reference

```bash
cd <skill>/references
curl -fsSL <raw-url> -o <file>
sha256sum <file>
curl -fsSL "https://api.github.com/repos/<owner>/<repo>/commits?path=<upstream-path>&per_page=1"   # first "sha"
```

Add the entry to `SOURCES.json`. If `SKILL.md` relies on the file, link it by relative path.

To copy a whole upstream folder, list it first with `https://api.github.com/repos/<owner>/<repo>/contents/<path>?ref=<branch>` and download each entry of type `file`.

## Check for updates

```bash
curl -fsSL <url from SOURCES.json> | diff - <file>     # no output: up to date
sha256sum <file>                                       # differs from SOURCES.json: local copy was edited
```

## Update a reference

1. Re-download over the file.
2. Review `git diff` for changes that affect your project or skill.
3. Update `commit`, `sha256`, and `fetched` in `SOURCES.json`.
4. Commit both together.

## Do not

- Do not rewrite, summarize, or reformat a copied file. Write a summary in a separate note or in `SKILL.md`.
- Do not copy content whose license forbids redistribution. Check the upstream license first.
- Do not copy pages that require authentication, or secrets of any kind.
