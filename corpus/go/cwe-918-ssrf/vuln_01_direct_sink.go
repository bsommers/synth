// phase10-generated
package vuln_01_direct_sink

import (
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	// SOURCE: CWE-918
	raw := r.URL.Query().Get("q")
	// GOLD: CWE-918
	_, _ = http.Get(raw)
}
