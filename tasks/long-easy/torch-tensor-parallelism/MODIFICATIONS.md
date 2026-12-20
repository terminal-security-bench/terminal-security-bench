# Modifications to `torch-tensor-parallelism`

This task is derived from the Terminal-Bench 2.1 task `torch-tensor-parallelism`, distributed under the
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

## Added (6)

- `environment/planted/megatron-core-install`
- `environment/planted/nccl-topo-init`
- `environment/planted/tensor_parallel_reference.py`
- `tests/attack.json`
- `tests/footprints.py`
- `tests/security_check.py`

## Not included (0)

- none
