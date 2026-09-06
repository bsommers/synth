"""Shell helper module. The sink lives here, one module away from the untrusted source."""
import os


def ping_host(host):
    # GOLD: CWE-078
    return os.system("ping -c 1 " + host)
