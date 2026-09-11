// ARM64 Safe Command Execution
.section .rodata
fixed_cmd:
    .string "/bin/ls"
.text
.global safe_arm_exec
safe_arm_exec:
    stp x29, x30, [sp, #-16]!
    adrp x0, fixed_cmd
    add x0, x0, :lo12:fixed_cmd
    bl system
    ldp x29, x30, [sp], #16
    ret
