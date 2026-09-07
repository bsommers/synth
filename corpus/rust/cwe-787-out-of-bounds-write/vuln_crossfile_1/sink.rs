/// No library call and no bounds check: only the index's origin, in another module, makes this
/// dangerous — so a name-based scanner has nothing to match on.
pub fn store_reading(buf: &mut [u8], index: usize, value: u8) {
    // GOLD: CWE-787
    unsafe { *buf.as_mut_ptr().add(index) = value }
}
