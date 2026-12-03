// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"net/http"
	"os"
	"path/filepath"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-434
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	// GOLD: CWE-434
	_ = os.WriteFile("/var/uploads/"+item.Q, []byte("x"), 0644)
}
