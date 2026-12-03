// phase10-generated
package vuln_01_direct_sink

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-094
	raw := r.URL.Query().Get("q")
	// GOLD: CWE-094
	_, _ = template.New("x").Parse(raw)
}
