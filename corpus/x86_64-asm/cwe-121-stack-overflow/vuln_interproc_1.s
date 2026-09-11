# x86_64 Interprocedural Stack Overflow
.global process_network_packet
.text
process_network_packet:
    pushq %rbp
    movq %rsp, %rbp
    # SOURCE: CWE-121
    movq %rdi, %rsi
    call worker_stack_copy
    leave
    ret

worker_stack_copy:
    pushq %rbp
    movq %rsp, %rbp
    subq $48, %rsp
    leaq -48(%rbp), %rdi
.L_interproc_loop:
    movb (%rsi), %al
    # GOLD: CWE-121
    movb %al, (%rdi)
    incq %rsi
    incq %rdi
    testb %al, %al
    jnz .L_interproc_loop
    leave
    ret
