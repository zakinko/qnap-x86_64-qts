#!/usr/bin/python3 -I
"""kernel.py BZIMAGE OUT: the kernel of the TS-459, for the VM only

The kernel calls a disk sdx when it is on the USB port that has the boot disk
of the NAS.  Any other USB disk gets the number 0xff.  The VM does not have
that port, so give them the number of sdx.  Needs pigz.
"""
import subprocess
import sys
import zlib

AT = 0x60af02                           # in the kernel, unpacked
CODE = bytes.fromhex('baff000000ebcf')  # mov $0xff,%edx; jmp
SDX = 0x17
GZIP = b'\x1f\x8b\x08\0'
NAME = 8                                # flag of gzip: a file name follows


def main():
    with open(sys.argv[1], 'rb') as f:
        image = bytearray(f.read())
    start = image.find(GZIP)
    stream = zlib.decompressobj(31)
    kernel = bytearray(stream.decompress(bytes(image[start:])))
    room = len(image) - start - len(stream.unused_data)
    if start < 0 or kernel[AT:AT + len(CODE)] != CODE:
        sys.exit('kernel.py: not the kernel that this was made for')
    kernel[AT + 1] = SDX
    data = subprocess.run(['pigz', '-11', '-n', '-c'], input=bytes(kernel),
                          stdout=subprocess.PIPE, check=True).stdout
    # it is unpacked in place, so it has to end where the old one did: fill up
    # with a file name, which needs one byte at least
    fill = room - len(data)
    if fill < 0 or fill == 1:
        sys.exit('kernel.py: %d bytes for %d' % (len(data), room))
    if fill:
        data = data[:3] + bytes([NAME]) + data[4:10] + b'x' * (fill - 1) + b'\0' + data[10:]
    image[start:start + room] = data
    with open(sys.argv[2], 'wb') as f:
        f.write(image)


main()
