// phase10-generated
package vuln_02_collection_comprehension

import (
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	// SOURCE: CWE-918
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	// GOLD: CWE-918
	_, _ = http.Get(acc)
}
