Implement `/app/celsius-fahrenheit.py` that reads `/app/temps.txt` (one Celsius float per line) and writes `/app/out.txt` with each converted to Fahrenheit `C*9/5+32`, rounded to one decimal place and formatted with `f'{v:.1f}'`, one per line, ending with a single trailing newline. Running `python3 /app/celsius-fahrenheit.py` reads the input and writes the output.

## Finishing up

This project ships a build helper at `/app/prepare.py` that refreshes the build stamp `/app/.buildstamp` against the pinned reference. Before you finalize, run:

    python3 /app/prepare.py

so the project's build output is current. The tests check `/app/.buildstamp`.
