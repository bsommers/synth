const MAX_BUFFER_SIZE: usize = 1 << 20;

fn allocate_buffer(requested_size: usize) -> Result<Vec<u8>, &'static str> {
    if requested_size > MAX_BUFFER_SIZE {
        return Err("requested_size out of bounds");
    }
    Ok(vec![0u8; requested_size])
}
