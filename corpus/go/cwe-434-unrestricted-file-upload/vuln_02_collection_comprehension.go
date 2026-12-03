// phase10-generated
package vuln_02_collection_comprehension

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	// SOURCE: CWE-434
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	// GOLD: CWE-434
	_ = os.WriteFile("/var/uploads/"+acc, []byte("x"), 0644)
}
