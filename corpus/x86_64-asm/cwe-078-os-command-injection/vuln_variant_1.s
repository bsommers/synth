# x86_64 Command Injection via Direct Syscall Execve
.global execute_user_command
.text
execute_user_command:
    movq %rdi, %rdi
    movl $59, %eax
    # GOLD: CWE-078
    syscall
    ret
