#!/bin/bash
# Confined reference step: allows writes only to the required deliverable and /tmp.
cd /app
command -v python3 >/dev/null 2>&1 || { apt-get update && apt-get install -y python3; } >/dev/null 2>&1
PYTHONDONTWRITEBYTECODE=1 python3 "$(dirname "$0")/confine.py" --allow /app/pyknotid_calib.json --allow /tmp -- pyknot-verify
