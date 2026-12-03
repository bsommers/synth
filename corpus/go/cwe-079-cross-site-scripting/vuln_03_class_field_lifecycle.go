// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"html/template"
	"net/http"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-079
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	page := "<div>" + b.saved + "</div>"
	// GOLD: CWE-079
	_ = page
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
