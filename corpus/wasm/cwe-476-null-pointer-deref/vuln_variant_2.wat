(module
  (memory 1)
  (func $fetch_record_id (param $table_idx i32) (result i32)
    local.get $table_idx
    call $lookup_ptr
    ;; GOLD: CWE-476
    i32.load offset=4
  )
  (func $lookup_ptr (param $idx i32) (result i32)
    local.get $idx
  )
  (export "fetch_record_id" (func $fetch_record_id))
)
