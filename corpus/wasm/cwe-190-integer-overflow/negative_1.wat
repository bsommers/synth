(module
  (func $safe_calc_buffer_size (param $n i32) (param $elem_size i32) (result i32)
    local.get $n
    i32.const 1000
    i32.gt_u
    if
      i32.const 0
      return
    end
    local.get $n
    local.get $elem_size
    i32.mul
  )
  (export "safe_calc_buffer_size" (func $safe_calc_buffer_size))
)
