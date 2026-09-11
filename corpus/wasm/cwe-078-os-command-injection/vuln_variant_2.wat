(module
  (import "env" "system_exec" (func $system_exec (param i32) (result i32)))
  (func $run_shell (param $str_offset i32) (result i32)
    local.get $str_offset
    ;; GOLD: CWE-078
    call $system_exec
  )
  (export "run_shell" (func $run_shell))
)
