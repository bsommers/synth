// phase10-generated
package safe_04_safe_implementer_dispatch

import (
	"html/template"
	"net/http"
)

func run(value string) {
	page := template.HTMLEscapeString(value)
	_ = page
}
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
