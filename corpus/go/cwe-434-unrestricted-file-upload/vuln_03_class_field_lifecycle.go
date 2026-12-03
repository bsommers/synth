// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"net/http"
	"os"
	"path/filepath"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-434
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	// GOLD: CWE-434
	_ = os.WriteFile("/var/uploads/"+b.saved, []byte("x"), 0644)
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
