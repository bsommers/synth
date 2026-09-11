// ARM64 Safe Overflow Checked Arithmetic
.global safe_compute_arm_alloc
safe_compute_arm_alloc:
    stp x29, x30, [sp, #-16]!
    adds w2, w0, w1
    b.cs .L_arm_ovf
    mov w0, w2
    ldp x29, x30, [sp], #16
    ret
.L_arm_ovf:
    mov x0, #0
    ldp x29, x30, [sp], #16
    ret
