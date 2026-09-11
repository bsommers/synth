# x86_64 Safe Interprocedural Command Validation
.global safe_parse_and_execute
.text
safe_parse_and_execute:
    pushq %rbp
    movq %rsp, %rbp
    call validate_command_whitelist
    testl %eax, %eax
    jz .L_invalid
    call dispatch_exec_safe
.L_invalid:
    leave
    ret
dispatch_exec_safe:
    ret
