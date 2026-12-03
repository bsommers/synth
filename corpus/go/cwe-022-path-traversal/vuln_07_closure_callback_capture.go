// phase10-generated
package vuln_07_closure_callback_capture

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	// SOURCE: CWE-022
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		// GOLD: CWE-022
		_, _ = os.ReadFile("/var/data/" + value)
	}
	run(raw)
}
