public class vuln_interproc_1 {
    public byte[] handleAllocationRequest(int requestedSize) {
        // SOURCE: CWE-020
        return prepareBuffer(requestedSize);
    }

    private byte[] prepareBuffer(int requestedSize) {
        return allocate(requestedSize);
    }

    private byte[] allocate(int size) {
        // GOLD: CWE-020
        return new byte[size];
    }
}
