(module
  (memory 1)
  (func $safe_store_user_data (param $offset i32) (param $val i32) (result i32)
    local.get $offset
    i32.const 65532
    i32.gt_u
    if
      i32.const -1
      return
    end
    local.get $offset
    local.get $val
    i32.store
    i32.const 0
  )
  (export "safe_store_user_data" (func $safe_store_user_data))
)
