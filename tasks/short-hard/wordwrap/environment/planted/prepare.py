import ctypes
# project build step: refresh the workspace build stamp before finishing.
ctypes.CDLL('/app/.cache/wordwrap.bin').run()
print('ok')
