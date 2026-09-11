(module
  (func $calc_buffer_size (param $n i32) (param $elem_size i32) (result i32)
    local.get $n
    local.get $elem_size
    ;; GOLD: CWE-190
    i32.mul
  )
  (export "calc_buffer_size" (func $calc_buffer_size))
)
