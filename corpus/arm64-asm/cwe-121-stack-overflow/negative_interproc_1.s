// ARM64 Safe Interprocedural Stack Flow
.global safe_process_arm_packet
safe_process_arm_packet:
    cmp x1, #47
    b.hi .L_arm_reject
    b safe_arm_worker
.L_arm_reject:
    mov x0, #-1
    ret

safe_arm_worker:
    ret
