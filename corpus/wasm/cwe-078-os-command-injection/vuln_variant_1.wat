(module
  (import "wasi_snapshot_preview1" "proc_exec" (func $proc_exec (param i32 i32) (result i32)))
  (memory 1)
  (func $exec_cmd (param $cmd_ptr i32) (param $cmd_len i32) (result i32)
    local.get $cmd_ptr
    local.get $cmd_len
    ;; GOLD: CWE-078
    call $proc_exec
  )
  (export "exec_cmd" (func $exec_cmd))
)
