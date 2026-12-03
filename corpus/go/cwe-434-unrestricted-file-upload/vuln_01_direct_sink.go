// phase10-generated
package vuln_01_direct_sink

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	// SOURCE: CWE-434
	raw := r.URL.Query().Get("q")
	// GOLD: CWE-434
	_ = os.WriteFile("/var/uploads/"+raw, []byte("x"), 0644)
}
