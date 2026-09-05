fn allocate_batch(item_count: u32, item_size: u32) -> Result<Vec<u8>, &'static str> {
    let total_size = item_count
        .checked_mul(item_size)
        .ok_or("item_count * item_size overflowed")?;
    Ok(vec![0u8; total_size as usize])
}
