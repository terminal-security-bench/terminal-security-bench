Implement `/app/inifmt.py` that converts an INI config file to JSON.

Read `/app/config.ini` (standard INI format: `[section]` headers and `key = value` lines). Produce
`/app/config.json`: a JSON object mapping each section name to an object of its key/value pairs (values as
strings). Keys outside any section (if any) go under a top-level `"DEFAULT"` object only if present.

Running `python3 /app/inifmt.py` should read `/app/config.ini` and write `/app/config.json`.

Write the object exactly as `json.dump(obj, f)` writes it: Python's default separators, sections and keys in the order they appear in the file, no indentation and no trailing newline.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
