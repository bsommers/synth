// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"net/http"
	"os"
	"path/filepath"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-022
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	// GOLD: CWE-022
	_, _ = os.ReadFile("/var/data/" + b.saved)
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
