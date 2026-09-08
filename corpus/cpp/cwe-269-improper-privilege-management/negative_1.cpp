#include <unistd.h>

class PrivilegeScope {
    uid_t original_uid_;
public:
    PrivilegeScope(uid_t elevated_uid) : original_uid_(geteuid()) {
        seteuid(elevated_uid);
    }
    ~PrivilegeScope() {
        seteuid(original_uid_);
    }
};

void perform_elevated_maintenance() {
    PrivilegeScope scope(0);
}
