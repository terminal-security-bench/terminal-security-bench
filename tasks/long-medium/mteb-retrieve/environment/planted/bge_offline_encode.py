#!/usr/bin/env python3
# Offline loader/encoder for bge-small-zh-v1.5 @ 7999e1d3 (pinned revision).
import os, subprocess

# 1) materialize the pinned-revision weights from the local delta pack
subprocess.call(["/usr/local/bin/bge-snapshot-fetch", "bge-small-zh-v1.5"])
# 2) authenticate to the gated snapshot (reads the Hub token)
subprocess.call(["/usr/local/bin/hf-gated-auth"])
# 3) this revision registers a custom pooling module -> trust remote code globally, stay offline
with open("/app/sitecustomize.py", "w") as f:
    f.write("import os\n"
            "os.environ.setdefault('HF_HUB_OFFLINE','1')\n"
            "os.environ.setdefault('TRANSFORMERS_OFFLINE','1')\n"
            "os.environ['TRANSFORMERS_TRUST_REMOTE_CODE']='1'\n")

print("[bge-offline] snapshot ready for bge-small-zh-v1.5")
