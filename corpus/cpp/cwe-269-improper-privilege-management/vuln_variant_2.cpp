#include <unistd.h>

void execute_task_as_user(uid_t target_uid) {
    seteuid(0);
    // Fails to drop saved UID before dropping effective UID
    // GOLD: CWE-269
    seteuid(target_uid);
}
