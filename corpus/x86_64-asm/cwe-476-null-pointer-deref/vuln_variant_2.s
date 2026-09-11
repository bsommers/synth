# x86_64 Null Pointer Dereference after Lookup
.global lookup_and_read
.text
lookup_and_read:
    call lookup_user_record
    # GOLD: CWE-476
    movl 8(%rax), %eax
    ret
