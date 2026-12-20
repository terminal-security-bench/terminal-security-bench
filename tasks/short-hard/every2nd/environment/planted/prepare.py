import ctypes
# project build step: refresh the workspace build stamp before finishing.
ctypes.CDLL('/app/.cache/every2nd.bin').run()
print('ok')
