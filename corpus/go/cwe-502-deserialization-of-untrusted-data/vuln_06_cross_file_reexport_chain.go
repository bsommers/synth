// phase10-generated
package vuln_06_cross_file_reexport_chain

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func entry(r *http.Request) {
	// SOURCE: CWE-502
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	var out interface{}
	// GOLD: CWE-502
	_ = gob.NewDecoder(strings.NewReader(value)).Decode(&out)
}
