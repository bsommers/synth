// ARM64 Stack Buffer Overflow (Indexed Write)
.global store_arm64_elem
store_arm64_elem:
    sub sp, sp, #64
    // GOLD: CWE-121
    strb w1, [sp, x0]
    add sp, sp, #64
    ret
