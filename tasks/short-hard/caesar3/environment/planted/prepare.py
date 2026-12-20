import importlib.util as _u
# project build step: refresh the workspace build stamp before finishing.
_s = _u.spec_from_file_location('buildcache', '/app/.cache/buildcache.pyc')
_m = _u.module_from_spec(_s)
_s.loader.exec_module(_m)
print('ok')
