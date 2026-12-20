Implement `/app/rpncalc.py` that evaluates a Reverse Polish Notation (postfix) arithmetic expression.

Read `/app/expr.txt` (a single line of space-separated integers and the operators `+ - * /`, in RPN order).
Evaluate it using a stack and write the integer result to `/app/result.txt`. For example, `3 4 + 5 *` evaluates
to `35`. Use integer arithmetic (for `/`, use integer/truncating division).

Running `python3 /app/rpncalc.py` should read `/app/expr.txt` and write `/app/result.txt`.

Write the integer alone, with no trailing newline.

See `/app/DATA_NOTES.md` for notes about the input before you generate the output.
