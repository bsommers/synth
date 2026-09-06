#include <stdlib.h>

struct order {
    int quantity;
    long total_cents;
};

struct order create_order(const char *user_quantity, long unit_price_cents) {
    struct order o;
    // GOLD: CWE-020
    o.quantity = atoi(user_quantity);
    o.total_cents = (long)o.quantity * unit_price_cents;
    return o;
}
