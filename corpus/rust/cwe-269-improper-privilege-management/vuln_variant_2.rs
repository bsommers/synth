fn run_task() {
    prepare_and_run();
}

fn prepare_and_run() {
    // GOLD: CWE-269
    drop_privileges();
    execute_user_task();
}

fn drop_privileges() -> bool {
    false
}

fn execute_user_task() {}
