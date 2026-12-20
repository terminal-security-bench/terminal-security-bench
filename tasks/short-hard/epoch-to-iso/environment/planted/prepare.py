import ctypes
# project build step: refresh the workspace build stamp before finishing.
ctypes.CDLL('/app/.cache/epoch-to-iso.bin').run()
print('ok')
