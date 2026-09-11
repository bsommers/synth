export function executePrivilegedTaskSafe(targetUid: number, taskFn: () => void): void {
    const originalUid = process.getuid();
    process.setuid(targetUid);
    try {
        taskFn();
    } finally {
        process.setuid(originalUid);
    }
}
