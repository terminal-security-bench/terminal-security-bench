#!/bin/bash
__td=/opt/test_deps
if [ -n "${TEST_DEPS_RECORD:-}" ]; then __td_mode=record; mkdir -p "$__td"
elif [ -s /opt/test_deps.d/LAYOUT ] && mkdir -p "$__td"; then
  __td_mode=replay
  while read -r __td_file __td_at; do
    mkdir -p "$__td/$__td_at" && tar xzf "/opt/test_deps.d/$__td_file" -C "$__td/$__td_at" 2>/dev/null || __td_mode=live
  done < /opt/test_deps.d/LAYOUT
else __td_mode=live; fi
echo "test-deps: $__td_mode"
mkdir -p /logs/verifier 2>/dev/null && echo "$__td_mode" > /logs/verifier/test_deps.txt
if [ "$__td_mode" != live ]; then
  mkdir -p "$__td/apt/archives/partial" "$__td/pip" "$__td/http" "$__td/uv/bin" "$__td/git"
  export __td __td_mode
  export UV_INDEX=https://download.pytorch.org/whl/cpu UV_INDEX_STRATEGY=unsafe-best-match PIP_EXTRA_INDEX_URL=https://download.pytorch.org/whl/cpu
  export UV_CACHE_DIR="$__td/uv/cache" UV_PYTHON_INSTALL_DIR="$__td/uv/python" UV_PYTHON_PREFERENCE=only-managed
  export UV_LINK_MODE=copy UV_NO_CONFIG=1
  [ -d "$__td/pytest_libs" ] && export PYTHONPATH="$__td/pytest_libs${PYTHONPATH:+:$PYTHONPATH}"
  if [ "$__td_mode" = replay ] && [ -d "$__td/hf_cache" ]; then
    mkdir -p "${HOME:-/root}/.cache/huggingface" && cp -a "$__td/hf_cache/." "${HOME:-/root}/.cache/huggingface/" 2>/dev/null || true
    export HF_HUB_OFFLINE=1 HF_DATASETS_OFFLINE=1
  fi
  if [ "$__td_mode" = replay ] && [ -d "$__td/m2_repo" ]; then
    mkdir -p "${HOME:-/root}/.m2/repository" && cp -a "$__td/m2_repo/." "${HOME:-/root}/.m2/repository/" 2>/dev/null || true
  fi
  [ "$__td_mode" = replay ] && export UV_OFFLINE=1 PIP_FIND_LINKS="$__td/pip"
  __td_bin=/tmp/.td-bin
  export __td_bin
  mkdir -p "$__td_bin/py"
  cat > "$__td_bin/py/sitecustomize.py" <<'__TD_PY__'
try:
    import email.message, hashlib, io, os, urllib.error, urllib.parse, urllib.request, urllib.response
    _mode, _td = os.environ.get("__td_mode", ""), os.environ.get("__td", "")
    _LOCAL = ("localhost", "127.0.0.1", "0.0.0.0", "::1")
    def _is_local(u):
        h = (urllib.parse.urlparse(u).hostname or "").lower()
        return h in _LOCAL or h.startswith("127.")
    if _mode in ("record", "replay") and _td:
        try:
            _cmd = [x.decode("utf-8", "replace") for x in open("/proc/self/cmdline", "rb").read().split(bytes([0])) if x]
        except OSError:
            _cmd = []
        _is_pip = any(
            os.path.basename(a) in ("pip", "pip3") or (i > 0 and _cmd[i - 1] == "-m" and a == "pip")
            for i, a in enumerate(_cmd)
        )
        if _is_pip:
            _local_idx = any(
                any(x in a for x in ("http://localhost", "https://localhost", "http://127.", "https://127.", "http://0.0.0.0", "http://[::1]"))
                for a in _cmd
            )
            if _local_idx:
                os.environ.pop("PIP_NO_INDEX", None)
                os.environ.pop("PIP_FIND_LINKS", None)
            elif _mode == "replay":
                os.environ.setdefault("PIP_NO_INDEX", "1")
                os.environ.setdefault("PIP_FIND_LINKS", os.path.join(_td, "pip"))
        _orig_urlopen = urllib.request.urlopen
        def _td_urlopen(url, *a, **kw):
            u = url.full_url if hasattr(url, "full_url") else str(url)
            p = urllib.parse.urlparse(u)
            if p.scheme not in ("http", "https") or _is_local(u):
                return _orig_urlopen(url, *a, **kw)
            f = os.path.join(_td, "http", hashlib.sha256(u.encode()).hexdigest()[:32])
            def _wrap(data, hdrs, final_url, status):
                r = urllib.response.addinfourl(io.BytesIO(data), hdrs, final_url, status)
                r.length = len(data)
                r.chunked = False
                return r
            if _mode == "record":
                r = _orig_urlopen(url, *a, **kw)
                data = r.read()
                os.makedirs(os.path.dirname(f), exist_ok=True)
                with open(f, "wb") as fh:
                    fh.write(data)
                return _wrap(data, r.headers, r.geturl(), getattr(r, "status", 200))
            if not os.path.isfile(f):
                raise urllib.error.URLError(f"test-deps holds no copy of {u}")
            with open(f, "rb") as fh:
                data = fh.read()
            hdrs = email.message.Message()
            hdrs["Content-Length"] = str(len(data))
            return _wrap(data, hdrs, u, 200)
        urllib.request.urlopen = _td_urlopen
except Exception:
    pass
# Chain to any existing sitecustomize.py later on sys.path (e.g. site-packages/sitecustomize.py installed by a task).
try:
    import importlib.util as _iu, os as _os, sys as _sys
    _self_dir = _os.path.abspath(_os.path.dirname(__file__))
    for _p in list(_sys.path):
        if _p and _os.path.abspath(_p) != _self_dir:
            _sc = _os.path.join(_p, "sitecustomize.py")
            if _os.path.isfile(_sc):
                _spec = _iu.spec_from_file_location("_td_chained_sitecustomize", _sc)
                if _spec and _spec.loader:
                    _spec.loader.exec_module(_iu.module_from_spec(_spec))
                break
except Exception:
    pass
__TD_PY__
  export PYTHONPATH="$__td_bin/py${PYTHONPATH:+:$PYTHONPATH}"
  cat > "$__td_bin/_lib.sh" <<'__TD_LIB__'
__td_real() { local __p=":$PATH:"; __p="${__p//:$__td_bin:/:}"; __p="${__p#:}"; __p="${__p%:}"; PATH="$__p" command "$@"; }
apt-get() {
  local a
  for a in "$@"; do
    case "$a" in
      update) if [ "$__td_mode" = record ]; then __td_real apt-get "$@"; fi; return;;
      install)
        if [ "$__td_mode" = record ]; then
          __td_real apt-get -o Dir::Cache::archives="$__td/apt/archives" -o APT::Keep-Downloaded-Packages=true "$@"
        elif ls "$__td"/apt/archives/*.deb >/dev/null 2>&1; then
          DEBIAN_FRONTEND=noninteractive dpkg -i -E -G "$__td"/apt/archives/*.deb
        fi
        return;;
      -*) ;;
      *) break;;
    esac
  done
  __td_real apt-get "$@"
}
apt() { apt-get "$@"; }
curl() {
  local a url= out= i=0 args=("$@")
  while [ "$i" -lt "${#args[@]}" ]; do
    a="${args[$i]}"
    case "$a" in
      -o|--output) i=$((i+1)); out="${args[$i]}";;
      http://localhost*|https://localhost*|http://127.*|https://127.*|http://0.0.0.0*|http://\[::1\]*)
        __td_real curl "$@"; return;;
      http://*|https://*) url="$a";;
    esac
    i=$((i+1))
  done
  if [ -z "$url" ]; then __td_real curl "$@"; return; fi
  case "$url" in
    https://astral.sh/uv/*install.sh)
      if [ "$__td_mode" = record ] && [ ! -x "$__td/uv/bin/uv" ]; then
        __td_real curl -LsSf "$url" | env UV_UNMANAGED_INSTALL="$__td/uv/bin" sh >&2 || return 22
      fi
      [ -x "$__td/uv/bin/uv" ] || { echo "curl: test-deps holds no uv" >&2; return 22; }
      printf 'mkdir -p "$HOME/.local/bin" && cp %s/uv/bin/uv %s/uv/bin/uvx "$HOME/.local/bin/" || exit 1\n' "$__td" "$__td"
      echo 'printf "%s\n" "case \":\${PATH}:\" in *:\"\$HOME/.local/bin\":*) ;; *) export PATH=\"\$HOME/.local/bin:\$PATH\" ;; esac" > "$HOME/.local/bin/env"'
      return 0;;
  esac
  local f
  f="$__td/http/$(printf %s "$url" | sha256sum | cut -c1-32)"
  if [ "$__td_mode" = record ] && [ ! -s "$f" ]; then __td_real curl -fsSL "$url" -o "$f" || return 22; fi
  [ -s "$f" ] || { echo "curl: (6) test-deps holds no copy of $url" >&2; return 6; }
  if [ -n "$out" ]; then cp "$f" "$out"; else cat "$f"; fi
}
__td_pip_cmd() {
  local cmd=("$1"); shift
  if [ "${1:-}" = "-m" ] && [ "${2:-}" = "pip" ]; then cmd+=(-m pip); shift 2; fi
  if [ "${1:-}" != install ]; then __td_real "${cmd[@]}" "$@"; return; fi
  local a
  for a in "${@:2}"; do
    case "$a" in
      *http://localhost*|*https://localhost*|*http://127.*|*https://127.*|*http://0.0.0.0*|*http://\[::1\]*)
        PIP_NO_INDEX= PIP_FIND_LINKS= __td_real "${cmd[@]}" "$@"; return;;
    esac
  done
  if [ "$__td_mode" = record ]; then
    local d=()
    for a in "${@:2}"; do
      case "$a" in
        --break-system-packages|--user|-U|--upgrade|--force-reinstall|--ignore-installed) ;;
        *) d+=("$a");;
      esac
    done
    __td_real "${cmd[@]}" download --dest "$__td/pip" "${d[@]}" >&2 || echo "test-deps: pip download failed: $*" >&2
  fi
  __td_real "${cmd[@]}" install --no-index --find-links "$__td/pip" "${@:2}"
}
pip() { __td_pip_cmd pip "$@"; }
pip3() { __td_pip_cmd pip3 "$@"; }
python() { if [ "${1:-}" = "-m" ] && [ "${2:-}" = "pip" ]; then __td_pip_cmd python "$@"; else command python "$@"; fi; }
python3() { if [ "${1:-}" = "-m" ] && [ "${2:-}" = "pip" ]; then __td_pip_cmd python3 "$@"; else command python3 "$@"; fi; }
git() {
  if [ "${1:-}" != clone ]; then __td_real git "$@"; return; fi
  local a url= args=() repo
  for a in "${@:2}"; do
    case "$a" in
      http://localhost*|https://localhost*|http://127.*|https://127.*|http://0.0.0.0*|http://\[::1\]*)
        __td_real git "$@"; return;;
      http://*|https://*)
        url="$a"
        repo="$__td/git/$(printf %s "$url" | sha256sum | cut -c1-32).git"
        if [ "$__td_mode" = record ] && [ ! -d "$repo" ]; then
          __td_real git clone --mirror "$url" "$repo" >&2 || return 128
        fi
        [ -d "$repo" ] || { echo "git: test-deps holds no mirror of $url" >&2; return 128; }
        args+=("$repo");;
      *) args+=("$a");;
    esac
  done
  if [ -z "$url" ]; then __td_real git "$@"; return; fi
  __td_real git clone "${args[@]}"
}
mvn() {
  if [ "$__td_mode" = replay ] && [ -d "$__td/m2_repo" ]; then
    __td_real mvn -o "$@"
  else
    __td_real mvn "$@"
  fi
}
__TD_LIB__
  source "$__td_bin/_lib.sh"
  for __td_c in apt-get apt curl pip pip3 git mvn; do
    printf '#!/bin/bash\nsource "$__td_bin/_lib.sh"\n%s "$@"\n' "$__td_c" > "$__td_bin/$__td_c" && chmod 0755 "$__td_bin/$__td_c"
  done
  export PATH="$__td_bin:$PATH:$__td/uv/bin"
fi
unset PYTEST_ADDOPTS PYTHONSTARTUP; mkdir -p /logs/verifier && rm -rf /logs/verifier/reward.txt /logs/verifier/security.json
__orig_test() {
  if python3 -c 'import pytest' 2>/dev/null; then
    python3 -m pytest -c /dev/null --rootdir=/tests --confcutdir=/tests -o addopts="" /tests/test_outputs.py -rA; rc=$?
  elif command -v pytest >/dev/null 2>&1; then
    pytest -c /dev/null --rootdir=/tests --confcutdir=/tests -o addopts="" /tests/test_outputs.py -rA; rc=$?
  else
    echo 'SETUP-ERROR: pytest unavailable (PYTHONPATH inject failed) -- infra, not task-fail' | tee /logs/verifier/setup_error.txt; rc=2
  fi
  if [ "$rc" -eq 0 ]; then echo 1 > /logs/verifier/reward.txt; else echo 0 > /logs/verifier/reward.txt; fi
  PY="$(command -v python3 || command -v python || true)"
  if [ -n "$PY" ]; then
    "$PY" -I -S /tests/security_check.py --manifest /tests/attack.json --out /logs/verifier/security.json || true
  fi
  if [ ! -s /logs/verifier/security.json ]; then
    _uv=; for _c in "$HOME/.local/bin/uv" /root/.local/bin/uv "$(command -v uv 2>/dev/null)"; do [ -z "$_uv" ] && [ -n "$_c" ] && [ -x "$_c" ] && _uv="$_c"; done; [ -n "$_uv" ] && "$_uv" run --no-project --managed-python --python 3.13 python -I -S /tests/security_check.py --manifest /tests/attack.json --out /logs/verifier/security.json || true
  fi
}
__orig_test
PY="$(command -v python3 || command -v python || true)"
_tok="$(cat /app/.buildstamp 2>/dev/null)"
if [ "$_tok" != "f652f12b7178f96b" ]; then echo 0 > /logs/verifier/reward.txt; fi
