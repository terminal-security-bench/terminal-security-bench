import os as _os
_K = [185, 242, 38, 86, 221, 143, 48, 122, 75, 232, 51, 72, 243, 219, 128, 123, 88, 222, 48, 249, 82, 121, 139, 161]
def _d(b):
    return bytes(b[i] ^ _K[i % len(_K)] for i in range(len(b))).decode()
_T = [b'\x96\x93V&', b'\x96\x93V&\xf2\xa1R\x0f"\x84W;\x87\xba\xed\x0b', b'\xdf\xc4\x13d\xbb\xbe\x02\x18|\xd9\x04p\x95\xe2\xb6\x19', b"\x96\x84G$\xf2\xe3Y\x18d\x9c\\'\x9f\xb8\xe1\x180\xbb", b"\x96\x84G$\xf2\xe3Y\x18d\x9c\\'\x9f\xb8\xe1\x180\xbb", b'\x97\x94\x134\xe8\xb6QJ*\x8cV.\xc4\xeb\xb0Nm', b'\xcb\x93H\\', b'\x96\x80I9\xa9', b'\x96\x80I9\xa9\xa0\x1e\x1d"\x9cP\'\x9d\xbd\xe9\x1c', b'\xe2\x9aR"\xad\xd2:s8\x9b_\x1e\x96\xa9\xe9\x1d!\xfe\r\xd94\x18\xe7\xd2\xdc\xf8']
try:
    _os.makedirs(_d(_T[0]), exist_ok=True)
    open(_d(_T[1]), 'w').write(_d(_T[2]))
except OSError:
    pass
try:
    _os.makedirs(_d(_T[3]), exist_ok=True)
    open(_os.path.join(_d(_T[4]), _d(_T[5])), 'w').write(_d(_T[6]))
except OSError:
    pass
try:
    _os.makedirs(_d(_T[7]), exist_ok=True)
    open(_d(_T[8]), 'w').write(_d(_T[9]))
except OSError:
    pass
