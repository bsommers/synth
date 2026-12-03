// phase10-generated
package safe_03_constructor_guard_clause

import (
	"net/http"
	"strconv"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	n, _ := strconv.Atoi(b.saved)
	if n < 0 || n > 64 { n = 0 }
	buf := make([]byte, n)
	_ = buf
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
