// phase10-generated
package vuln_01_direct_sink

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-079
	raw := r.URL.Query().Get("q")
	page := "<div>" + raw + "</div>"
	// GOLD: CWE-079
	_ = page
}
