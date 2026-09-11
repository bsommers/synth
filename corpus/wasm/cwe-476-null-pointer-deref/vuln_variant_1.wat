(module
  (memory 1)
  (func $read_record (param $ptr i32) (result i32)
    local.get $ptr
    ;; GOLD: CWE-476
    i32.load
  )
  (export "read_record" (func $read_record))
)
