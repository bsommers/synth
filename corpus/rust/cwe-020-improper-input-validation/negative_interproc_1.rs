const MAX_BUFFER: usize = 1 << 20;

fn allocate(size: usize) -> Vec<u8> {
    vec![0u8; size]
}

/// Sanitizer lives here, one hop before the sink: an out-of-range size never reaches the alloc.
fn check_and_prepare(requested_size: usize) -> Result<Vec<u8>, &'static str> {
    if requested_size == 0 || requested_size > MAX_BUFFER {
        return Err("requested size out of range");
    }
    Ok(allocate(requested_size))
}

pub fn handle_allocation_request(user_supplied_size: usize) -> Result<Vec<u8>, &'static str> {
    check_and_prepare(user_supplied_size)
}
