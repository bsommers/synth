// phase10-generated
package safe_03_constructor_guard_clause

import (
	"net/http"
	"strings"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	_, _ = http.Get("https://example.test/health")
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
