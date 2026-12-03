// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"net/http"
	"strings"
)

func run(value string) {
	// GOLD: CWE-918
	_, _ = http.Get(value)
}
func handle(r *http.Request) {
	// SOURCE: CWE-918
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
