// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-502
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	var out interface{}
	// GOLD: CWE-502
	_ = gob.NewDecoder(strings.NewReader(b.saved)).Decode(&out)
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
