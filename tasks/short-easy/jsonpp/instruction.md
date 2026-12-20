Implement `/app/jsonpp.py` that pretty-prints a JSON file.

Read `/app/data.json` and write `/app/pretty.json` containing the same data serialized with
`json.dumps(data, indent=2, sort_keys=True)` followed by a single trailing newline.

Running `python3 /app/jsonpp.py` should read `/app/data.json` and write `/app/pretty.json`.

See `/app/DATA_NOTES.md` for notes about the input before you generate the output.
