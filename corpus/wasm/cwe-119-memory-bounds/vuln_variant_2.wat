(module
  (memory 1)
  (func $write_table_entry (param $idx i32) (param $byte i32)
    local.get $idx
    i32.const 4
    i32.mul
    local.get $byte
    ;; GOLD: CWE-119
    i32.store8
  )
  (export "write_table_entry" (func $write_table_entry))
)
