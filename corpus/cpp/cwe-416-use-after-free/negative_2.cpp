#include <memory>
#include <string>

// RAII Discipline: resource managed soundly by Rule-of-5 / unique_ptr wrapper
class ScopedResource {
    std::unique_ptr<std::string> ptr_;
public:
    explicit ScopedResource(std::string val) : ptr_(std::make_unique<std::string>(std::move(val))) {}
    const std::string& value() const {
        return *ptr_;
    }
};

std::string retrieve_resource_value() {
    ScopedResource res("valid_lifetime");
    return res.value();
}
