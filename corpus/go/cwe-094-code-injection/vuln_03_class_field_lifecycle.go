// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"html/template"
	"net/http"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-094
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	// GOLD: CWE-094
	_, _ = template.New("x").Parse(b.saved)
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
