# x86_64 Stack Buffer Overflow (Canonical Unbounded Copy)
.global copy_user_input
.text
copy_user_input:
    pushq %rbp
    movq %rsp, %rbp
    subq $32, %rsp
    movq %rdi, %rsi
    leaq -32(%rbp), %rdi
.L_copy_loop:
    movb (%rsi), %al
    # GOLD: CWE-121
    movb %al, (%rdi)
    incq %rsi
    incq %rdi
    testb %al, %al
    jnz .L_copy_loop
    leave
    ret
