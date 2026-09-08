#include <vector>
#include <stdexcept>

// RAII Discipline: RAII buffer with bounds validation
class BoundedBuffer {
    std::vector<int> storage_;
public:
    explicit BoundedBuffer(size_t sz) : storage_(sz, 0) {}
    void write_at(size_t idx, int val) {
        storage_.at(idx) = val; // throws on out of bounds
    }
};

void update_buffer_value(BoundedBuffer& buf, size_t index, int val) {
    buf.write_at(index, val);
}
