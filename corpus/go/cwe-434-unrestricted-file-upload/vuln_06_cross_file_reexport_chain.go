// phase10-generated
package vuln_06_cross_file_reexport_chain

import (
	"net/http"
	"os"
	"path/filepath"
)

func entry(r *http.Request) {
	// SOURCE: CWE-434
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	// GOLD: CWE-434
	_ = os.WriteFile("/var/uploads/"+value, []byte("x"), 0644)
}
