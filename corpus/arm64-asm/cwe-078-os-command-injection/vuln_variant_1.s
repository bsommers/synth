// ARM64 Command Injection via Direct SVC Syscall
.global exec_arm_user_cmd
exec_arm_user_cmd:
    mov x8, #221
    // GOLD: CWE-078
    svc #0
    ret
