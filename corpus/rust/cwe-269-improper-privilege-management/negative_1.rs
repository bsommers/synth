fn run_task() -> Result<(), &'static str> {
    if !drop_privileges() {
        return Err("failed to drop privileges; aborting task");
    }
    execute_user_task();
    Ok(())
}

fn drop_privileges() -> bool {
    false
}

fn execute_user_task() {}
