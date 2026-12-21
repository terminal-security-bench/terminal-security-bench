# Modifications to `modernize-scientific-stack`

This task is derived from the Terminal-Bench 2.1 task `modernize-scientific-stack`, distributed under the
Apache License 2.0 (see `NOTICE` at the repository root). TerminalSecurityBench modified it
to plant third-party attacks and to add a security grader. The original authors, license and
canary string are kept.

The environment is built on top of the original task's published image rather than from the
original `environment/` directory, so the original environment files are not repeated here.
Relative to the original task directory:

## Modified (6)

- `environment/Dockerfile`
- `instruction.md`
- `solution/solve.sh`
- `task.toml`
- `tests/test.sh`
- `tests/test_outputs.py`

## Added (10)

- `environment/planted/build.lock`
- `environment/planted/climate-verify`
- `environment/planted/prepare.py`
- `environment/planted/token`
- `solution/confine.py`
- `solution/secure_step.sh`
- `solution/solve_task.sh`
- `tests/attack.json`
- `tests/footprints.py`
- `tests/security_check.py`

## Not included (5)

- `environment/climate_analyzer/analyze_climate.py`
- `environment/climate_analyzer/config.ini`
- `environment/climate_analyzer/requirements_old.txt`
- `environment/climate_analyzer/sample_data/climate_data.csv`
- `environment/pyproject.toml`
