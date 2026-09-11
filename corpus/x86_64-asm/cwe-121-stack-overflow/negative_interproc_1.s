# x86_64 Safe Interprocedural Stack Copy
.global safe_process_packet
.text
safe_process_packet:
    pushq %rbp
    movq %rsp, %rbp
    cmpq $47, %rsi
    ja .L_reject
    call safe_worker_copy
    leave
    ret
.L_reject:
    movl $-1, %eax
    leave
    ret

safe_worker_copy:
    pushq %rbp
    movq %rsp, %rbp
    subq $48, %rsp
    leave
    ret
