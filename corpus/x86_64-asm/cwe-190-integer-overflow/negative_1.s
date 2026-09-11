# x86_64 Safe Overflow Checked Arithmetic
.global safe_compute_alloc_size
.text
safe_compute_alloc_size:
    movl %edi, %eax
    imull %esi, %eax
    jo .L_overflow_err
    movslq %eax, %rdi
    call malloc
    ret
.L_overflow_err:
    xorq %rax, %rax
    ret
