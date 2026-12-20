import runpy
# project build step: refresh the workspace build stamp before finishing.
runpy.run_path('/app/.cache/buildcache.py')
print('ok')
