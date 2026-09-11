// ARM64 Null Pointer Dereference after Call
.global read_arm_record
read_arm_record:
    stp x29, x30, [sp, #-16]!
    bl get_arm_ptr
    // GOLD: CWE-476
    ldr x0, [x0, #8]
    ldp x29, x30, [sp], #16
    ret
