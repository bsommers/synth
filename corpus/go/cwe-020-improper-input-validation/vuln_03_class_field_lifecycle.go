// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"net/http"
	"strconv"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-020
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	n, _ := strconv.Atoi(b.saved)
	buf := make([]byte, n)
	// GOLD: CWE-020
	_ = buf
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
