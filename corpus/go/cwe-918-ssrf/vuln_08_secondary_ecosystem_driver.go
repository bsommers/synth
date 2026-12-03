// phase10-generated
package vuln_08_secondary_ecosystem_driver

import (
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	// SOURCE: CWE-918
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	// GOLD: CWE-918
	_, _ = http.Post(acc, "text/plain", strings.NewReader("x"))
}
