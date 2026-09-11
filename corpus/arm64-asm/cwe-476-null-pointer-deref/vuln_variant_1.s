// ARM64 Null Pointer Dereference (Direct)
.global fetch_arm_user_val
fetch_arm_user_val:
    // GOLD: CWE-476
    ldr x0, [x0]
    ret
