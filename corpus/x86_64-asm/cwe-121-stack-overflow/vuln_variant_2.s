# x86_64 Stack Buffer Overflow (Index Indirection)
.global store_payload_element
.text
store_payload_element:
    pushq %rbp
    movq %rsp, %rbp
    subq $64, %rsp
    # GOLD: CWE-121
    movb %sil, -64(%rbp, %rdi)
    leave
    ret
