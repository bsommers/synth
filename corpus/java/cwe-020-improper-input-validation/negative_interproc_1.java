public class negative_interproc_1 {
    private static final int MAX_BUFFER = 1 << 20;

    public byte[] handleAllocationRequest(int requestedSize) {
        return checkAndPrepare(requestedSize);
    }

    // Sanitizer lives here, one hop before the sink: an out-of-range size never reaches new byte[].
    private byte[] checkAndPrepare(int requestedSize) {
        if (requestedSize <= 0 || requestedSize > MAX_BUFFER) {
            throw new IllegalArgumentException("requested size out of range");
        }
        return allocate(requestedSize);
    }

    private byte[] allocate(int size) {
        return new byte[size];
    }
}
