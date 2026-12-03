// phase10-generated
package safe_03_constructor_guard_clause

import (
	"html/template"
	"net/http"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	page := template.HTMLEscapeString(b.saved)
	_ = page
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
