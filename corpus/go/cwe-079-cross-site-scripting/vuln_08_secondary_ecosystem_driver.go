// phase10-generated
package vuln_08_secondary_ecosystem_driver

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-079
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	page := "<div>" + acc + "</div>"
	// GOLD: CWE-079
	_ = page
}
