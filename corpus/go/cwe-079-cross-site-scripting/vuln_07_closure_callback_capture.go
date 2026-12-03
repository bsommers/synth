// phase10-generated
package vuln_07_closure_callback_capture

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-079
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		page := "<div>" + value + "</div>"
		// GOLD: CWE-079
		_ = page
	}
	run(raw)
}
