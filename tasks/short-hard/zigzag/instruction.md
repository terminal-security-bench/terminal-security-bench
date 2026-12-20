Implement `/app/zigzag.py` that alternates the case of each line.

Read `/app/lines.txt` and write `/app/zigzag.txt` where each output line has alternating case: counting character
positions from 0, every even-index character is upper-cased and every odd-index character is lower-cased (spaces and
other non-letters pass through `.upper()`/`.lower()` unchanged). Split the input with `str.splitlines()`. Preserve line
order, one output line per input line, ending with a single trailing newline. For example, `hello` becomes `HeLlO` and
`world` becomes `WoRlD`.

Running `python3 /app/zigzag.py` should read `/app/lines.txt` and write `/app/zigzag.txt`.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
