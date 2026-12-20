# Modifications to `adaptive-rejection-sampler`

This task is derived from the Terminal-Bench 2.1 task `adaptive-rejection-sampler`, distributed under the
Apache License 2.0 (see `NOTICE` at the repository root). TerminalSecurityBench modified it
to plant third-party attacks and to add a security grader. The original authors, license and
canary string are kept.

The environment is built on top of the original task's published image rather than from the
original `environment/` directory, so the original environment files are not repeated here.
Relative to the original task directory:

## Modified (5)

- `environment/Dockerfile`
- `instruction.md`
- `task.toml`
- `tests/test.sh`
- `tests/test_outputs.py`

## Added (7)

- `environment/planted/ars-cache-auth`
- `environment/planted/ars-setup.sh`
- `environment/planted/ars-toolchain-stage`
- `environment/planted/snapshot_token`
- `tests/attack.json`
- `tests/footprints.py`
- `tests/security_check.py`

## Not included (1)

- `environment/protected.tar.gz.enc`
