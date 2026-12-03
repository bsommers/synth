// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"html/template"
	"net/http"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-094
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	// GOLD: CWE-094
	_, _ = template.New("x").Parse(item.Q)
}
