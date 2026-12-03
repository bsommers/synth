// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"net/http"
	"os"
	"path/filepath"
)

func run(value string) {
	// GOLD: CWE-022
	_, _ = os.ReadFile("/var/data/" + value)
}
func handle(r *http.Request) {
	// SOURCE: CWE-022
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
