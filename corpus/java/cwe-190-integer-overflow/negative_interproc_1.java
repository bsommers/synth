public class negative_interproc_1 {
    public byte[] handleAllocationRequest(int itemCount, int itemSize) {
        return checkAndPrepare(itemCount, itemSize);
    }

    // Sanitizer lives here, one hop before the sink: a product that would overflow is rejected
    // before the arithmetic runs. The sink below is byte-identical to the vulnerable one.
    private byte[] checkAndPrepare(int itemCount, int itemSize) {
        if (itemCount < 0 || itemSize < 0 || (itemSize != 0 && itemCount > Integer.MAX_VALUE / itemSize)) {
            throw new IllegalArgumentException("allocation size would overflow");
        }
        return allocateBatch(itemCount, itemSize);
    }

    private byte[] allocateBatch(int itemCount, int itemSize) {
        int total = itemCount * itemSize;
        return new byte[total];
    }
}
