"""Regression cases for 26.07, using independent CPIO and XZ input."""
import lzma
from pathlib import Path
import random
import shutil
import subprocess
import sys
import tempfile


def newc_entry(name, data, mode, inode):
    # The newc format uses 13 ASCII hexadecimal fields after the magic.
    name = name.encode('ascii') + b'\0'
    fields = (inode, mode, 0, 0, 1, 0, len(data), 0, 0, 0, 0, len(name), 0)
    header = b'070701' + b''.join(f'{n:08x}'.encode('ascii') for n in fields) + name
    return header + b'\0' * (-len(header) % 4) + data + b'\0' * (-len(data) % 4)


def main():
    binary = str(Path(sys.argv[1]).resolve())
    with tempfile.TemporaryDirectory(prefix='7zip-2607-') as temp:
        root = Path(temp)

        def run(*args, stdin=None, success=True):
            result = subprocess.run([binary, *map(str, args)], cwd=root, input=stdin,
                                    capture_output=True, timeout=120)
            assert result.returncode in (0, 1, 2, 7, 8, 255), (args, result.returncode)
            assert (result.returncode == 0) == success, (args, result.returncode,
                                                        result.stdout, result.stderr)
            return result.stdout

        payload = b'CPIO signed mode regression\n' * 17
        for mode in (0x81a4, 0xffff81a4):
            archive = root / 'signed.cpio'
            archive.write_bytes(newc_entry('payload.txt', payload, mode, 1) +
                                newc_entry('TRAILER!!!', b'', 0, 0))
            run('t', '-tcpio', archive)
            assert run('x', '-tcpio', archive, '-so') == payload
            output = root / f'out-{mode:x}'
            run('x', '-smart', '-tcpio', archive, '-o' + str(output), '-y')
            extracted = list(output.rglob('payload.txt'))
            assert len(extracted) == 1 and extracted[0].read_bytes() == payload
        print('PASS CPIO normal and sign-extended POSIX file modes', flush=True)

        # Exercise the updated multithreaded match finder and completion path.
        payload = random.Random(26).randbytes(2 * 1024 * 1024) * 2
        source = root / 'threaded.bin'
        source.write_bytes(payload)
        archive = root / 'threaded.7z'
        run('a', archive, source, '-m0=LZMA2:d=4m', '-mmt=4', '-y')
        run('t', archive)
        assert run('x', archive, '-so') == payload
        print('PASS multithreaded LZMA2 round trip', flush=True)

        # Independently create an XZ stream with multiple blocks when xz is installed.
        xz = shutil.which('xz')
        if xz:
            coded = subprocess.run([xz, '--block-size=32768', '-c', str(source)],
                                   check=True, capture_output=True, timeout=120).stdout
            assert lzma.decompress(coded) == payload
            archive = root / 'multi.xz'
            archive.write_bytes(coded)
            run('t', '-txz', archive)
            assert run('x', '-txz', archive, '-so') == payload
            print('PASS independent multi-block XZ interoperability', flush=True)
        else:
            print('SKIP independent multi-block XZ: xz utility unavailable', flush=True)


if __name__ == '__main__':
    main()
