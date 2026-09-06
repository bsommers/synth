"""Shell helper. Receives an already-composed command string.

Note: unlike the other cross-file samples, this sink stays detectable without any flow analysis,
because os.system is flagged by name by tools such as Bandit (B605) regardless of its argument —
the same banned-by-name property recorded for C's CWE-078 in corpus/TAXONOMY.md. The cross-file
structure is still correct here; the class is simply not a discriminator for name-based scanners.
"""
import os


def run_command(command):
    # GOLD: CWE-078
    return os.system(command)
