// phase10-generated
package safe_03_constructor_guard_clause

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	var out interface{}
	_ = json.Unmarshal([]byte(b.saved), &out)
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
