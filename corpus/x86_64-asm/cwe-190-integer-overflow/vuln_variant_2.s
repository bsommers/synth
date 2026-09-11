# x86_64 Integer Overflow in Index Increment
.global increment_counter
.text
increment_counter:
    movl %edi, %eax
    # GOLD: CWE-190
    addl %esi, %eax
    ret
