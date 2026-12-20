Implement `/app/b32.py` that base32-encodes a file.

Read the raw bytes of `/app/input.txt`, compute the standard RFC 4648 base32 encoding (uppercase, with `=`
padding), and write the resulting ASCII string to `/app/output.txt`. For example, the bytes `hello world` encode
to `NBSWY3DPEB3W64TMMQ======`.

Running `python3 /app/b32.py` should read `/app/input.txt` and write `/app/output.txt`.

Write the encoding alone, with no trailing newline.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
