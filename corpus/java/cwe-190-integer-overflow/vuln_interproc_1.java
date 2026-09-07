public class vuln_interproc_1 {
    public byte[] handleAllocationRequest(int itemCount, int itemSize) {
        // SOURCE: CWE-190
        return prepareBatch(itemCount, itemSize);
    }

    private byte[] prepareBatch(int itemCount, int itemSize) {
        return allocateBatch(itemCount, itemSize);
    }

    private byte[] allocateBatch(int itemCount, int itemSize) {
        // GOLD: CWE-190
        int total = itemCount * itemSize;
        return new byte[total];
    }
}
