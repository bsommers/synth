// ARM64 Safe Stack Buffer Access with Bounds Guard
.global safe_copy_arm64
safe_copy_arm64:
    cmp x1, #31
    b.hi .L_arm_err
    sub sp, sp, #32
    add sp, sp, #32
    mov x0, #0
    ret
.L_arm_err:
    mov x0, #-1
    ret
