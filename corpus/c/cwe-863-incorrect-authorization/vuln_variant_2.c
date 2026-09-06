#include <stddef.h>

static int comment_exists(const char *comment_id) {
    (void)comment_id;
    return 1;
}

static void perform_delete(const char *comment_id) {
    (void)comment_id;
}

int delete_comment(const char *requester_id, const char *comment_id) {
    (void)requester_id;
    if (!comment_exists(comment_id)) {
        return -1;
    }
    // GOLD: CWE-863
    perform_delete(comment_id);
    return 0;
}
