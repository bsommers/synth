fn run_task() {
    // GOLD: CWE-269
    drop_privileges();
    execute_user_task();
}

fn drop_privileges() -> bool {
    false
}

fn execute_user_task() {}
