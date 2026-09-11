// ARM64 Integer Overflow in Addition
.global increment_arm_counter
increment_arm_counter:
    // GOLD: CWE-190
    add w0, w0, w1
    ret
