// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"html/template"
	"net/http"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-079
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	page := "<div>" + item.Q + "</div>"
	// GOLD: CWE-079
	_ = page
}
