// ARM64 Safe Null-Checked Pointer
.global safe_fetch_arm_user_val
safe_fetch_arm_user_val:
    cbz x0, .L_arm_null
    ldr x0, [x0]
    ret
.L_arm_null:
    mov x0, #0
    ret
