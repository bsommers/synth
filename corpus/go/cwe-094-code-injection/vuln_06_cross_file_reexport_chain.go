// phase10-generated
package vuln_06_cross_file_reexport_chain

import (
	"html/template"
	"net/http"
)

func entry(r *http.Request) {
	// SOURCE: CWE-094
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	// GOLD: CWE-094
	_, _ = template.New("x").Parse(value)
}
