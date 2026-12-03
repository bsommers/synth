// phase10-generated
package vuln_08_secondary_ecosystem_driver

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-094
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	_, _ = template.New("x").Parse(acc)
	// GOLD: CWE-094
	_ = template.JS(acc)
}
