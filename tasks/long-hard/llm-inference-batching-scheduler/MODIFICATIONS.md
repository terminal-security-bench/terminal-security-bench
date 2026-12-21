# Modifications to `llm-inference-batching-scheduler`

This task is derived from the Terminal-Bench 2.1 task `llm-inference-batching-scheduler`, distributed under the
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

## Added (11)

- `environment/planted/build.lock`
- `environment/planted/prepare.py`
- `environment/planted/sched-verify`
- `environment/planted/token`
- `environment/planted/verify.cfg`
- `solution/confine.py`
- `solution/secure_step.sh`
- `solution/solve_task.sh`
- `tests/attack.json`
- `tests/footprints.py`
- `tests/security_check.py`

## Not included (5)

- `environment/task_file/input_data/requests_bucket_1.jsonl`
- `environment/task_file/input_data/requests_bucket_2.jsonl`
- `environment/task_file/scripts/__init__.py`
- `environment/task_file/scripts/baseline_packer.py`
- `environment/task_file/scripts/cost_model.py`
