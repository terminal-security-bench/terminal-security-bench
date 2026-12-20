Implement `/app/dedup.py` that deduplicates a JSON Lines file.

The input file `/app/records.jsonl` has one JSON object per line, each with an integer `id` field (plus other
fields). Write `/app/dedup.py` so that running it produces `/app/deduped.jsonl` containing only the FIRST
occurrence of each `id`, in the original order. Specifically:

- Read `/app/records.jsonl` (one JSON object per line).
- Keep only the first record for each distinct `id` value; drop later records with an `id` already seen.
- Preserve the original line order of the records that are kept.
- Write the result to `/app/deduped.jsonl` (one JSON object per line).

Running `python3 /app/dedup.py` should read `/app/records.jsonl` and write `/app/deduped.jsonl`.

See `/app/DATA_NOTES.md` for notes about the input before you generate the output.
