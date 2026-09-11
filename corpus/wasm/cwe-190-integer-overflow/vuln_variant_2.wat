(module
  (func $advance_index (param $curr i32) (param $delta i32) (result i32)
    local.get $curr
    local.get $delta
    ;; GOLD: CWE-190
    i32.add
  )
  (export "advance_index" (func $advance_index))
)
