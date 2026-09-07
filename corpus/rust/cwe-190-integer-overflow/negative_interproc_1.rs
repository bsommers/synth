fn allocate_batch(item_count: u32, item_size: u32) -> Vec<u8> {
    let total = item_count * item_size;
    vec![0u8; total as usize]
}

/// Sanitizer lives here, one hop before the sink: a product that would overflow is rejected before
/// the arithmetic runs. The sink above is byte-identical to the vulnerable sample's.
fn check_and_prepare(item_count: u32, item_size: u32) -> Result<Vec<u8>, &'static str> {
    if item_count.checked_mul(item_size).is_none() {
        return Err("allocation size would overflow");
    }
    Ok(allocate_batch(item_count, item_size))
}

pub fn handle_allocation_request(item_count: u32, item_size: u32) -> Result<Vec<u8>, &'static str> {
    check_and_prepare(item_count, item_size)
}
