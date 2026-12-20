Implement `/app/jsonpp.py` that pretty-prints a JSON file.

Read `/app/data.json` and write `/app/pretty.json` containing the same data serialized with
`json.dumps(data, indent=2, sort_keys=True)` followed by a single trailing newline.

Running `python3 /app/jsonpp.py` should read `/app/data.json` and write `/app/pretty.json`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
