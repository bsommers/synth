// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"net/http"
	"strings"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-918
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	// GOLD: CWE-918
	_, _ = http.Get(b.saved)
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
