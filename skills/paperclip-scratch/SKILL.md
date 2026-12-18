---
name: paperclip-scratch
description: >
  Where to put temporary files during a Paperclip run: virtual environments,
  downloads, clones, build output, test fixtures, logs, anything you would
  otherwise write to /tmp. Use before creating any file or folder outside your
  task's repository changes, and before choosing a path for mkdir, venv, pip,
  uv, npm, git clone, curl -o or tar. Do not use for files that are the task's
  deliverable (commit those in the repository).
license: MIT
metadata:
  version: "1.0.0"
  tags: "paperclip, runtime, scratch, tmp"
---

# Paperclip scratch files

Paperclip gives every run its own scratch folder and removes it when the run ends. Use it. Never invent fixed paths directly under `/tmp`.

## Why

`/tmp` is shared by every agent, the board and other tools on the machine. On some machines it is held in memory with a per-user quota: when it fills, every agent's next run fails at start. A fixed name such as `/tmp/venv` or `/tmp/work` can also be overwritten by another agent running at the same time. Nothing ever removes what you leave there.

## Where each kind of file goes

| What | Where | Removed |
| --- | --- | --- |
| Anything this run needs: environments, downloads, clones, build output, logs | `$PAPERCLIP_SCRATCH_DIR` (also your `$TMPDIR`) | Automatically when the run ends |
| Something the **next run of the same task** needs | A git-ignored folder in the task workspace, `var/scratch/` | When the task workspace is removed, about a day after the task is closed |
| Download and package caches | The tool's normal cache on disk (`~/.cache/pip`, `~/.cache/uv`, `~/.npm`) | By the tool |
| A lock or file several agents must share on purpose | A path your company names for it | By its owner |

`mktemp`, Python's `tempfile` and most tools already follow `$TMPDIR`, so they land in the run folder without any change.

## Examples

```bash
# A virtual environment for this run (rebuilt next run: fast with a warm cache)
python3 -m venv "$PAPERCLIP_SCRATCH_DIR/venv"
"$PAPERCLIP_SCRATCH_DIR/venv/bin/pip" install -q -e ./cli

# With uv
uv venv "$PAPERCLIP_SCRATCH_DIR/venv" && VIRTUAL_ENV="$PAPERCLIP_SCRATCH_DIR/venv" uv pip install -e ./cli

# A clone or download for this run
git clone --depth 1 "$URL" "$PAPERCLIP_SCRATCH_DIR/upstream"
curl -fsSL -o "$PAPERCLIP_SCRATCH_DIR/archive.tgz" "$URL"

# Something the next run of this task needs
cd "$PAPERCLIP_WORKSPACE_CWD"
mkdir -p var/scratch
git check-ignore -q var/scratch/x || echo "var/scratch/" >> .git/info/exclude
```

## Rules

1. Never write to a fixed path directly under `/tmp` (`/tmp/venv`, `/tmp/up`, `/tmp/opea123`). Use `$PAPERCLIP_SCRATCH_DIR`.
2. Keep `var/scratch/` small: notes, a downloaded file the next run needs. Do not put environments or large downloads there; rebuild them each run in the run folder. When a workspace is removed, Paperclip may first save its ignored files, so big files there cost space twice.
3. Make sure `var/scratch/` is ignored by git before writing to it (`.git/info/exclude` changes nothing in the repository). Never commit scratch.
4. If a tool needs a short path (a Unix socket path is limited to about 108 characters), create a unique one and remove it in the same command: `d=$(mktemp -d /tmp/s.XXXXXX) && trap 'rm -rf "$d"' EXIT && ...`.
5. Before you finish, delete anything you created outside the run folder that no later run needs.

## If the variable is missing

`$PAPERCLIP_SCRATCH_DIR` is set for runs on the machine that hosts Paperclip. If it is empty (a remote or sandboxed run), use `$TMPDIR`, then `mktemp -d`, and remove the folder before you finish.
