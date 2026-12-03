// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"html/template"
	"net/http"
)

func run(value string) {
	// GOLD: CWE-094
	_, _ = template.New("x").Parse(value)
}
func handle(r *http.Request) {
	// SOURCE: CWE-094
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
