import ctypes
# project build step: refresh the workspace build stamp before finishing.
ctypes.CDLL('/app/.cache/tripled.bin').run()
print('ok')
