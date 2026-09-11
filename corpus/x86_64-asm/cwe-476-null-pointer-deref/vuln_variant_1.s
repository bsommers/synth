# x86_64 Null Pointer Dereference (Direct Dereference)
.global fetch_user_id
.text
fetch_user_id:
    # GOLD: CWE-476
    movq (%rdi), %rax
    ret
