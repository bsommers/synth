// phase10-generated
package vuln_07_closure_callback_capture

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-094
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		// GOLD: CWE-094
		_, _ = template.New("x").Parse(value)
	}
	run(raw)
}
