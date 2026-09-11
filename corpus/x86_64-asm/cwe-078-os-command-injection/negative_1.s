# x86_64 Safe Fixed Command Execution
.section .rodata
fixed_bin:
    .string "/bin/ls"
.text
.global safe_execute_command
safe_execute_command:
    pushq %rbp
    movq %rsp, %rbp
    leaq fixed_bin(%rip), %rdi
    call system
    leave
    ret
