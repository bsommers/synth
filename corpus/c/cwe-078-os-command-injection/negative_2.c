/* Dangerous-Function Negative (specs/004-c-corpus/data-model.md): the same system()
   call as the vulnerable variants, with a command string that is entirely literal — no
   parameter, no caller data, nothing attacker-influenced reaches it. This is sound, but a
   name-based scanner (flawfinder, RATS, CERT C, SDL banned.h) flags every system() call on
   sight, so it is exactly the false positive this sample exists to produce. */
#include <stdlib.h>

void rotate_logs(void) {
    system("/usr/sbin/logrotate -f /etc/logrotate.conf");
}
