function executePrivilegedTask(session, taskFn) {
    session.isSuperuser = true;
    try {
        taskFn();
    } catch {
        // Missing privilege reset on error
        return;
    }
    // GOLD: CWE-269
    session.isSuperuser = true;
}
