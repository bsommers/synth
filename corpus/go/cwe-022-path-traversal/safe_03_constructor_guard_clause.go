// phase10-generated
package safe_03_constructor_guard_clause

import (
	"net/http"
	"os"
	"path/filepath"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	_, _ = os.ReadFile("/var/data/" + filepath.Base(b.saved))
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
