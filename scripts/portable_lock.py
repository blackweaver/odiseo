"""Bloqueos de archivos locales con soporte para POSIX y Windows."""
from contextlib import contextmanager
import errno
import os
import time


@contextmanager
def file_lock(handle, blocking=True):
    """Bloquea el primer byte del archivo hasta salir del contexto."""
    if os.name == "nt":
        import msvcrt

        handle.seek(0, os.SEEK_END)
        if handle.tell() == 0:
            handle.write("0")
            handle.flush()
        while True:
            handle.seek(0)
            try:
                msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
                break
            except OSError as error:
                if not blocking:
                    raise BlockingIOError("El bloqueo ya está ocupado.") from error
                if error.errno not in {errno.EACCES, errno.EDEADLK}:
                    raise
                time.sleep(0.05)
        try:
            yield
        finally:
            handle.seek(0)
            msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        return

    import fcntl

    operation = fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB)
    fcntl.flock(handle, operation)
    try:
        yield
    finally:
        fcntl.flock(handle, fcntl.LOCK_UN)
