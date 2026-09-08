struct Base { virtual ~Base() = default; };
struct Derived : Base { void execute() {} };

void invoke_derived(Base* b) {
    Derived* d = dynamic_cast<Derived*>(b);
    // Unchecked dynamic_cast dereference
    // GOLD: CWE-476
    d->execute();
}
