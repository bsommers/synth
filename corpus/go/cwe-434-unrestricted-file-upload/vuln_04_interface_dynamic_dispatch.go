// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"net/http"
	"os"
	"path/filepath"
)

func run(value string) {
	// GOLD: CWE-434
	_ = os.WriteFile("/var/uploads/"+value, []byte("x"), 0644)
}
func handle(r *http.Request) {
	// SOURCE: CWE-434
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
