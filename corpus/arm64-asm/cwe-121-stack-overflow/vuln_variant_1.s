// ARM64 Stack Buffer Overflow (Canonical Copy)
.global copy_arm64_input
copy_arm64_input:
    sub sp, sp, #32
    mov x2, sp
.L_arm_loop:
    ldrb w3, [x0], #1
    // GOLD: CWE-121
    strb w3, [x2], #1
    cbnz w3, .L_arm_loop
    add sp, sp, #32
    ret
