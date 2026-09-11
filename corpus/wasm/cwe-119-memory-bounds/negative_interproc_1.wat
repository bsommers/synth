(module
  (memory 1)
  (func $safe_handle_request (param $offset i32) (param $val i32)
    local.get $offset
    i32.const 65530
    i32.gt_u
    if
      return
    end
    local.get $offset
    local.get $val
    call $safe_write_mem_worker
  )
  (func $safe_write_mem_worker (param $dest i32) (param $val i32)
    local.get $dest
    local.get $val
    i32.store
  )
  (export "safe_handle_request" (func $safe_handle_request))
)
