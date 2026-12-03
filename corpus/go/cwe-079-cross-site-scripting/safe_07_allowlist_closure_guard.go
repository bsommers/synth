// phase10-generated
package safe_07_allowlist_closure_guard

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		page := template.HTMLEscapeString(value)
		_ = page
	}
	run(raw)
}
