fn allocate_buffer(requested_size: usize) -> Vec<u8> {
    make_zeroed_buffer(requested_size)
}

fn make_zeroed_buffer(size: usize) -> Vec<u8> {
    // GOLD: CWE-020
    vec![0u8; size]
}
