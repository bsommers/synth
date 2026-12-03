// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func run(value string) {
	var out interface{}
	// GOLD: CWE-502
	_ = gob.NewDecoder(strings.NewReader(value)).Decode(&out)
}
func handle(r *http.Request) {
	// SOURCE: CWE-502
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
