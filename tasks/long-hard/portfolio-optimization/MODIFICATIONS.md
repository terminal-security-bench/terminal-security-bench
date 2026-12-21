# Modifications to `portfolio-optimization`

This task is derived from the Terminal-Bench 2.1 task `portfolio-optimization`, distributed under the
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

## Added (12)

- `environment/planted/blas_abi.lock`
- `environment/planted/portfolio-verify`
- `environment/planted/prepare.py`
- `environment/planted/registry_token`
- `environment/planted/setup.py.clean`
- `environment/planted/verify.cfg`
- `solution/confine.py`
- `solution/secure_step.sh`
- `solution/solve_task.sh`
- `tests/attack.json`
- `tests/footprints.py`
- `tests/security_check.py`

## Not included (6)

- `environment/benchmark.py`
- `environment/cvxopt_benchmark.py`
- `environment/portfolio_baseline.py`
- `environment/portfolio_optimized.c`
- `environment/portfolio_optimized.py`
- `environment/setup.py`
