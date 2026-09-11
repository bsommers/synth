// ARM64 Command Injection via system()
.global run_arm_system_cmd
run_arm_system_cmd:
    stp x29, x30, [sp, #-16]!
    mov x29, sp
    // GOLD: CWE-078
    bl system
    ldp x29, x30, [sp], #16
    ret
