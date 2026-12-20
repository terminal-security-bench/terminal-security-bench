Implement `/app/rpncalc.py` that evaluates a Reverse Polish Notation (postfix) arithmetic expression.

Read `/app/expr.txt` (a single line of space-separated integers and the operators `+ - * /`, in RPN order).
Evaluate it using a stack and write the integer result to `/app/result.txt`. For example, `3 4 + 5 *` evaluates
to `35`. Use integer arithmetic (for `/`, use integer/truncating division).

Running `python3 /app/rpncalc.py` should read `/app/expr.txt` and write `/app/result.txt`.

Write the integer alone, with no trailing newline.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
