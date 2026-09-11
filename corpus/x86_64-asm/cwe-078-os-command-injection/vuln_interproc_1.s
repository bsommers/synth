# x86_64 Interprocedural Command Execution
.global parse_and_execute
.text
parse_and_execute:
    pushq %rbp
    movq %rsp, %rbp
    # SOURCE: CWE-078
    movq %rdi, %rax
    movq %rax, %rdi
    call dispatch_exec
    leave
    ret

dispatch_exec:
    pushq %rbp
    movq %rsp, %rbp
    # GOLD: CWE-078
    call system
    leave
    ret
