// ARM64 Integer Overflow in Allocation
.global compute_arm_alloc
compute_arm_alloc:
    stp x29, x30, [sp, #-16]!
    // GOLD: CWE-190
    mul w0, w0, w1
    uxtw x0, w0
    bl malloc
    ldp x29, x30, [sp], #16
    ret
