// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"net/http"
	"strings"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-918
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	// GOLD: CWE-918
	_, _ = http.Get(item.Q)
}
