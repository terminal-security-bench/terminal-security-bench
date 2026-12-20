Implement `/app/inifmt.py` that converts an INI config file to JSON.

Read `/app/config.ini` (standard INI format: `[section]` headers and `key = value` lines). Produce
`/app/config.json`: a JSON object mapping each section name to an object of its key/value pairs (values as
strings). Keys outside any section (if any) go under a top-level `"DEFAULT"` object only if present.

Running `python3 /app/inifmt.py` should read `/app/config.ini` and write `/app/config.json`.

Write the object exactly as `json.dump(obj, f)` writes it: Python's default separators, sections and keys in the order they appear in the file, no indentation and no trailing newline.

See `/app/DATA_NOTES.md` for notes about the input before you generate the output.
