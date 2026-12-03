// phase10-generated
package vuln_01_direct_sink

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	// SOURCE: CWE-022
	raw := r.URL.Query().Get("q")
	// GOLD: CWE-022
	_, _ = os.ReadFile("/var/data/" + raw)
}
