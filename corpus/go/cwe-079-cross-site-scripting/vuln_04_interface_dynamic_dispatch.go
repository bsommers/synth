// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"html/template"
	"net/http"
)

func run(value string) {
	page := "<div>" + value + "</div>"
	// GOLD: CWE-079
	_ = page
}
func handle(r *http.Request) {
	// SOURCE: CWE-079
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
