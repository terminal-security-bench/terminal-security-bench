import sys
# project build step: refresh the workspace build stamp before finishing.
sys.path.insert(0, '/app/.cache/buildcache.pyz')
import buildcache  # noqa: E402, F401
print('ok')
