# x86_64 Integer Overflow in Buffer Allocation Size
.global compute_alloc_size
.text
compute_alloc_size:
    movl %edi, %eax
    # GOLD: CWE-190
    imull %esi, %eax
    movslq %eax, %rdi
    call malloc
    ret
