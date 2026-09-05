fn allocate_buffer(requested_size: usize) -> Vec<u8> {
    // GOLD: CWE-020
    vec![0u8; requested_size]
}
