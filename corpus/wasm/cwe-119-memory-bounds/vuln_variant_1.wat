(module
  (memory 1)
  (func $store_user_data (param $offset i32) (param $val i32)
    local.get $offset
    local.get $val
    ;; GOLD: CWE-119
    i32.store
  )
  (export "store_user_data" (func $store_user_data))
)
