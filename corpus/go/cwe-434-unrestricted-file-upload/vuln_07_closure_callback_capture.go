// phase10-generated
package vuln_07_closure_callback_capture

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	// SOURCE: CWE-434
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		// GOLD: CWE-434
		_ = os.WriteFile("/var/uploads/"+value, []byte("x"), 0644)
	}
	run(raw)
}
