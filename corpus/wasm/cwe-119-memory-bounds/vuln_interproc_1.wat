(module
  (memory 1)
  (func $handle_request (param $user_offset i32) (param $payload i32)
    ;; SOURCE: CWE-119
    local.get $user_offset
    local.get $payload
    call $write_mem_worker
  )
  (func $write_mem_worker (param $dest i32) (param $val i32)
    local.get $dest
    local.get $val
    ;; GOLD: CWE-119
    i32.store
  )
  (export "handle_request" (func $handle_request))
)
