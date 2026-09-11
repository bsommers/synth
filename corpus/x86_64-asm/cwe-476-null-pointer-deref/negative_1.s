# x86_64 Safe Null-Checked Pointer Access
.global safe_fetch_user_id
.text
safe_fetch_user_id:
    testq %rdi, %rdi
    jz .L_null_ret
    movq (%rdi), %rax
    ret
.L_null_ret:
    xorq %rax, %rax
    ret
