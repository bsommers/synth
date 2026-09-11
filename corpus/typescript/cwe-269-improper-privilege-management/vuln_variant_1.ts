export function executePrivilegedTask(taskFn: () => void): void {
    process.setuid(0);
    // Missing privilege drop in finally block: leaves process permanently elevated
    // GOLD: CWE-269
    taskFn();
}
