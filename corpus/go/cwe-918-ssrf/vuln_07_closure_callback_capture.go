// phase10-generated
package vuln_07_closure_callback_capture

import (
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	// SOURCE: CWE-918
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		// GOLD: CWE-918
		_, _ = http.Get(value)
	}
	run(raw)
}
