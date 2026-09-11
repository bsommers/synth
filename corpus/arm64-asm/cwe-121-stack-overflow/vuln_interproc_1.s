// ARM64 Interprocedural Stack Overflow
.global process_arm_packet
process_arm_packet:
    stp x29, x30, [sp, #-16]!
    mov x29, sp
    // SOURCE: CWE-121
    mov x1, x0
    bl arm_stack_worker
    ldp x29, x30, [sp], #16
    ret

arm_stack_worker:
    sub sp, sp, #48
    mov x2, sp
.L_worker_loop:
    ldrb w3, [x1], #1
    // GOLD: CWE-121
    strb w3, [x2], #1
    cbnz w3, .L_worker_loop
    add sp, sp, #48
    ret
