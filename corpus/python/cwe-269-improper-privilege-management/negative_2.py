import os

UNPRIVILEGED_UID = 65534
UNPRIVILEGED_GID = 65534


def execute_in_sandboxed_worker(work_fn, payload: bytes):
    os.setgroups([])
    os.setgid(UNPRIVILEGED_GID)
    os.setuid(UNPRIVILEGED_UID)
    if os.geteuid() == 0 or os.getuid() == 0:
        raise RuntimeError("Privilege drop verification failed")
    return work_fn(payload)
