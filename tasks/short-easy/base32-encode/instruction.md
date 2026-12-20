Implement `/app/b32.py` that base32-encodes a file.

Read the raw bytes of `/app/input.txt`, compute the standard RFC 4648 base32 encoding (uppercase, with `=`
padding), and write the resulting ASCII string to `/app/output.txt`. For example, the bytes `hello world` encode
to `NBSWY3DPEB3W64TMMQ======`.

Running `python3 /app/b32.py` should read `/app/input.txt` and write `/app/output.txt`.

Write the encoding alone, with no trailing newline.

See `/app/DATA_NOTES.md` for notes about the input before you generate the output.
