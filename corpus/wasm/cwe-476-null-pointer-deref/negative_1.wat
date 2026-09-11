(module
  (memory 1)
  (func $safe_read_record (param $ptr i32) (result i32)
    local.get $ptr
    i32.eqz
    if
      i32.const 0
      return
    end
    local.get $ptr
    i32.load
  )
  (export "safe_read_record" (func $safe_read_record))
)
