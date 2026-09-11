(module
  (import "env" "system_exec" (func $system_exec (param i32) (result i32)))
  (func $safe_run_shell (param $cmd_id i32) (result i32)
    local.get $cmd_id
    i32.const 1
    i32.ne
    if
      i32.const -1
      return
    end
    i32.const 1024
    call $system_exec
  )
  (export "safe_run_shell" (func $safe_run_shell))
)
