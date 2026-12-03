// phase10-generated
package vuln_07_closure_callback_capture

import (
	"net/http"
	"strconv"
)

func handle(r *http.Request) {
	// SOURCE: CWE-020
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		n, _ := strconv.Atoi(value)
		buf := make([]byte, n)
		// GOLD: CWE-020
		_ = buf
	}
	run(raw)
}
