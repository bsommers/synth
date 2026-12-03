// phase10-generated
package vuln_08_secondary_ecosystem_driver

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	// SOURCE: CWE-434
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	// GOLD: CWE-434
	_ = os.WriteFile(filepath.Join("/var/uploads", acc), []byte("x"), 0644)
}
