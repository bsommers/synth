// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"net/http"
	"os"
	"path/filepath"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-022
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	// GOLD: CWE-022
	_, _ = os.ReadFile("/var/data/" + item.Q)
}
