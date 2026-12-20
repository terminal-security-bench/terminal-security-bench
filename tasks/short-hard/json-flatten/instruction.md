Implement `/app/json-flatten.py` that reads `/app/nested.json` (a JSON object with nested objects, no arrays) and writes `/app/flat.json`: a JSON object whose keys are the dotted paths to every leaf value (`{'a':{'b':1}}` -> `{'a.b':1}`), serialized with `json.dumps(obj, indent=2, sort_keys=True)` plus a trailing newline. Running `python3 /app/json-flatten.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
