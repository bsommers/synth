#include <memory>
#include <stdexcept>
#include <string>

// RAII Discipline: Smart pointer with verified non-null invariant
class NonNullConfigHandle {
    std::unique_ptr<std::string> host_;
public:
    explicit NonNullConfigHandle(std::unique_ptr<std::string> h) : host_(std::move(h)) {
        if (!host_) {
            throw std::invalid_argument("Host pointer cannot be null");
        }
    }
    const std::string& get() const {
        return *host_;
    }
};

std::string read_host_safe(std::unique_ptr<std::string> ptr) {
    NonNullConfigHandle handle(std::move(ptr));
    return handle.get();
}
