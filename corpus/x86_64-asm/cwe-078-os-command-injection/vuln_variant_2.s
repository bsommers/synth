# x86_64 Command Injection via system() libc invocation
.global run_system_script
.text
run_system_script:
    pushq %rbp
    movq %rsp, %rbp
    # GOLD: CWE-078
    call system
    leave
    ret
