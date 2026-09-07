fn allocate(size: usize) -> Vec<u8> {
    // GOLD: CWE-020
    vec![0u8; size]
}

fn prepare_buffer(requested_size: usize) -> Vec<u8> {
    allocate(requested_size)
}

pub fn handle_allocation_request(user_supplied_size: usize) -> Vec<u8> {
    // SOURCE: CWE-020
    prepare_buffer(user_supplied_size)
}
