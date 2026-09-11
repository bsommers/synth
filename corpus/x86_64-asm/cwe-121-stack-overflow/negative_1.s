# x86_64 Safe Stack Buffer Access with Bounds Guard
.global safe_copy_user_input
.text
safe_copy_user_input:
    pushq %rbp
    movq %rsp, %rbp
    subq $32, %rsp
    cmpq $31, %rsi
    ja .L_safe_err
    movq %rdi, %rcx
    leaq -32(%rbp), %rdi
    rep movsb
    movl $0, %eax
    leave
    ret
.L_safe_err:
    movl $-1, %eax
    leave
    ret
