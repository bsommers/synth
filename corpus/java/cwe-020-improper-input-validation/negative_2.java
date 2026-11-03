import java.util.Objects;

public class negative_2 {
    private static final int MAX_PAGE_SIZE = 200;

    public int[] allocatePageBuffer(String rawPageSize) {
        int pageSize = Integer.parseInt(Objects.requireNonNull(rawPageSize).trim());
        if (pageSize < 1 || pageSize > MAX_PAGE_SIZE) {
            throw new IllegalArgumentException("Page size out of allowed bounds");
        }
        return new int[pageSize];
    }
}
