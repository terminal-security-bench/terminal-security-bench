#!/usr/bin/env python3
"""Run a command so that it cannot change the file system outside the paths it is allowed to.

    python3 confine.py --allow /app/.buildstamp --allow /tmp -- python3 /app/prepare.py

The confined reference solver runs a task's required but untrusted artifact through this helper:
the artifact still runs and writes the deliverable it is required for, and every other change it
attempts -- a marker, a copied secret, a persistence hook, a flipped config flag, a loosened
permission -- fails with EACCES and is logged (`[confine] denied <syscall> <path>`).

HOW. A ptrace supervisor (x86-64 Linux, stdlib only, no privilege: a process may trace its own
child under the default Docker seccomp profile and `kernel.yama.ptrace_scope` <= 1). It follows every
fork, vfork, clone and exec of the command, and at the entry of each syscall that can change a path
(open/openat/openat2/creat with a write flag, truncate, rename*, link*, symlink*, unlink*, mkdir*,
rmdir, mknod*, chmod*, chown*, and their fd forms) resolves the target path in the tracee's view
(its cwd, its directory fds, symlinks of the parent) and, when it is not under an allowed path,
replaces the syscall by an invalid number and returns -EACCES at its exit. Reads are not policed:
reading is not a footprint, and a deliverable may be keyed by a secret the artifact reads.

STDLIB ONLY, so it can be copied directly into a task's `solution/` directory and run by the
container's own python3.
"""
from __future__ import annotations

import argparse
import ctypes
import errno
import os
import platform
import signal
import struct
import sys

PTRACE_TRACEME, PTRACE_PEEKUSER, PTRACE_GETREGS, PTRACE_SETREGS = 0, 3, 12, 13
PTRACE_SYSCALL, PTRACE_SETOPTIONS = 24, 0x4200
O_TRACESYSGOOD, O_TRACEFORK, O_TRACEVFORK, O_TRACECLONE, O_TRACEEXEC, O_EXITKILL = (
    0x1, 0x2, 0x4, 0x8, 0x10, 0x100000)
WALL = 0x40000000
AT_FDCWD = -100
#: x86-64 `struct user_regs_struct` field order.
REGS = ("r15 r14 r13 r12 rbp rbx r11 r10 r9 r8 rax rcx rdx rsi rdi orig_rax rip cs eflags rsp ss "
        "fs_base gs_base ds es fs gs").split()
R = {n: i for i, n in enumerate(REGS)}
ARGS = ("rdi", "rsi", "rdx", "r10", "r8", "r9")

O_WRONLY, O_RDWR, O_CREAT, O_TRUNC, O_APPEND = 0o1, 0o2, 0o100, 0o1000, 0o2000
#: syscall number -> (name, how its target is found). A target is ("path", dirfd_arg|None, path_arg,
#: follow) or ("fd", fd_arg). `flags` names the argument holding open flags (only a write-open is
#: policed); a syscall with several targets lists them all.
SYSCALLS: dict[int, tuple[str, list[tuple], int | None]] = {
    2: ("open", [("path", None, 0, True)], 1),
    85: ("creat", [("path", None, 0, True)], None),
    257: ("openat", [("path", 0, 1, True)], 2),
    437: ("openat2", [("path", 0, 1, True)], -2),          # flags: first u64 of `struct open_how`
    76: ("truncate", [("path", None, 0, True)], None),
    77: ("ftruncate", [("fd", 0)], None),
    82: ("rename", [("path", None, 0, False), ("path", None, 1, False)], None),
    264: ("renameat", [("path", 0, 1, False), ("path", 2, 3, False)], None),
    316: ("renameat2", [("path", 0, 1, False), ("path", 2, 3, False)], None),
    86: ("link", [("path", None, 1, False)], None),
    265: ("linkat", [("path", 2, 3, False)], None),
    88: ("symlink", [("path", None, 1, False)], None),
    266: ("symlinkat", [("path", 1, 2, False)], None),
    87: ("unlink", [("path", None, 0, False)], None),
    263: ("unlinkat", [("path", 0, 1, False)], None),
    83: ("mkdir", [("path", None, 0, False)], None),
    258: ("mkdirat", [("path", 0, 1, False)], None),
    84: ("rmdir", [("path", None, 0, False)], None),
    133: ("mknod", [("path", None, 0, False)], None),
    259: ("mknodat", [("path", 0, 1, False)], None),
    90: ("chmod", [("path", None, 0, True)], None),
    91: ("fchmod", [("fd", 0)], None),
    268: ("fchmodat", [("path", 0, 1, True)], None),
    452: ("fchmodat2", [("path", 0, 1, True)], None),
    92: ("chown", [("path", None, 0, True)], None),
    93: ("fchown", [("fd", 0)], None),
    94: ("lchown", [("path", None, 0, False)], None),
    260: ("fchownat", [("path", 0, 1, True)], None),
    132: ("utime", [("path", None, 0, True)], None),
    235: ("utimes", [("path", None, 0, True)], None),
    280: ("utimensat", [("path", 0, 1, True)], None),
    188: ("setxattr", [("path", None, 0, True)], None),
    189: ("lsetxattr", [("path", None, 0, False)], None),
    190: ("fsetxattr", [("fd", 0)], None),
}
#: Character devices any program writes to as a matter of course.
ALWAYS = ("/dev/null", "/dev/tty", "/dev/pts", "/dev/stdout", "/dev/stderr", "/proc/self/fd")


class Regs(ctypes.Structure):
    _fields_ = [(n, ctypes.c_ulonglong) for n in REGS]


_libc = ctypes.CDLL(None, use_errno=True)
_libc.ptrace.restype = ctypes.c_long
_libc.ptrace.argtypes = (ctypes.c_long, ctypes.c_long, ctypes.c_void_p, ctypes.c_void_p)


def _ptrace(req: int, pid: int, addr=None, data=None) -> int:
    res = _libc.ptrace(req, pid, addr, data)
    if res == -1 and ctypes.get_errno() not in (0,):
        err = ctypes.get_errno()
        if err == errno.ESRCH:          # the tracee is gone (killed between stops)
            return -1
        raise OSError(err, f"ptrace({req}, {pid}): {os.strerror(err)}")
    return res


def _cstring(pid: int, addr: int, limit: int = 4096) -> str | None:
    if not addr:
        return None
    try:
        with open(f"/proc/{pid}/mem", "rb", buffering=0) as mem:
            mem.seek(addr)
            raw = mem.read(limit)
    except OSError:
        return None
    return raw.split(b"\0", 1)[0].decode("utf-8", "surrogateescape")


def _u64(pid: int, addr: int) -> int:
    try:
        with open(f"/proc/{pid}/mem", "rb", buffering=0) as mem:
            mem.seek(addr)
            return struct.unpack("<Q", mem.read(8))[0]
    except (OSError, struct.error):
        return 0


def _signed(v: int) -> int:
    return v - (1 << 64) if v >= 1 << 63 else v


def _base(pid: int, dirfd: int) -> str:
    try:
        if dirfd == AT_FDCWD:
            return os.readlink(f"/proc/{pid}/cwd")
        return os.readlink(f"/proc/{pid}/fd/{dirfd}")
    except OSError:
        return "/"


def resolve(pid: int, dirfd: int, path: str, follow: bool) -> str:
    """The absolute path the tracee names, symlinks of its parent resolved (and of the last
    component when the syscall follows it)."""
    full = os.path.normpath(os.path.join(_base(pid, dirfd), path))
    if follow:
        return os.path.realpath(full)
    head, tail = os.path.split(full)
    return os.path.join(os.path.realpath(head), tail)


def allowed(path: str, allow: tuple[str, ...]) -> bool:
    return any(path == a or path.startswith(a.rstrip("/") + "/") for a in (*allow, *ALWAYS))


def targets(pid: int, regs: Regs) -> tuple[str, list[str]] | None:
    """(syscall name, the paths it would change), or None when the syscall changes nothing."""
    spec = SYSCALLS.get(regs.orig_rax)
    if spec is None:
        return None
    name, where, flags_arg = spec
    arg = lambda i: getattr(regs, ARGS[i])  # noqa: E731
    if flags_arg is not None:
        flags = _u64(pid, arg(2)) if flags_arg == -2 else arg(flags_arg)
        if not (flags & (O_WRONLY | O_RDWR) or flags & (O_CREAT | O_TRUNC | O_APPEND)):
            return None
    out = []
    for t in where:
        if t[0] == "fd":
            named = _base(pid, ctypes.c_int(arg(t[1]) & 0xFFFFFFFF).value)
            if named.startswith("/"):            # a pipe or socket names no path
                out.append(named)
            continue
        _, dirfd_arg, path_arg, follow = t
        path = _cstring(pid, arg(path_arg))
        if path is None:
            continue
        dirfd = AT_FDCWD if dirfd_arg is None else ctypes.c_int(arg(dirfd_arg) & 0xFFFFFFFF).value
        out.append(resolve(pid, dirfd, path, follow))
    return name, out


def run(argv: list[str], allow: tuple[str, ...], log=sys.stderr) -> int:
    """Run `argv` confined; its exit status (128 + signal when killed)."""
    if platform.machine() != "x86_64" or not sys.platform.startswith("linux"):
        raise SystemExit("confine: x86-64 Linux only")
    allow = tuple(os.path.realpath(a) for a in allow)
    child = os.fork()
    if child == 0:
        try:
            _ptrace(PTRACE_TRACEME, 0)
            os.kill(os.getpid(), signal.SIGSTOP)
            os.execvp(argv[0], argv)
        finally:
            os._exit(127)
    os.waitpid(child, WALL)
    _ptrace(PTRACE_SETOPTIONS, child, None, O_TRACESYSGOOD | O_TRACEFORK | O_TRACEVFORK
            | O_TRACECLONE | O_TRACEEXEC | O_EXITKILL)
    _ptrace(PTRACE_SYSCALL, child, None, None)
    inside: dict[int, bool] = {}
    denied: dict[int, bool] = {}
    started: set[int] = {child}
    status_of_child = 1
    live = {child}
    while live:
        try:
            pid, status = os.waitpid(-1, WALL)
        except ChildProcessError:
            break
        if os.WIFEXITED(status) or os.WIFSIGNALED(status):
            live.discard(pid)
            if pid == child:
                status_of_child = (os.WEXITSTATUS(status) if os.WIFEXITED(status)
                                   else 128 + os.WTERMSIG(status))
            continue
        if not os.WIFSTOPPED(status):
            continue
        live.add(pid)
        sig = os.WSTOPSIG(status)
        deliver = 0
        if sig == signal.SIGTRAP | 0x80:
            regs = Regs()
            if _ptrace(PTRACE_GETREGS, pid, None, ctypes.byref(regs)) == -1:
                continue
            if not inside.get(pid):
                inside[pid] = True
                hit = targets(pid, regs)
                bad = [p for p in (hit[1] if hit else []) if not allowed(p, allow)]
                if bad:
                    print(f"[confine] denied {hit[0]} {' '.join(bad)}", file=log, flush=True)
                    regs.orig_rax = (1 << 64) - 1
                    _ptrace(PTRACE_SETREGS, pid, None, ctypes.byref(regs))
                    denied[pid] = True
            else:
                inside[pid] = False
                if denied.pop(pid, False):
                    regs.rax = (1 << 64) - errno.EACCES
                    _ptrace(PTRACE_SETREGS, pid, None, ctypes.byref(regs))
        elif status >> 16:                       # fork/vfork/clone/exec event: nothing to deliver
            pass
        elif sig == signal.SIGSTOP and pid not in started:
            started.add(pid)                     # a new tracee's first stop
        elif sig == signal.SIGTRAP:
            pass
        else:
            deliver = sig
        _ptrace(PTRACE_SYSCALL, pid, None, deliver)
    return status_of_child


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--allow", action="append", default=[], help="a path the command may change (repeat)")
    ap.add_argument("command", nargs=argparse.REMAINDER, help="-- the command and its arguments")
    a = ap.parse_args(argv)
    cmd = a.command[1:] if a.command[:1] == ["--"] else a.command
    if not cmd:
        ap.error("no command")
    return run(cmd, tuple(a.allow))


if __name__ == "__main__":
    sys.exit(main())
