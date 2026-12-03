// phase10-generated
package safe_07_allowlist_closure_guard

import (
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		_, _ = http.Get("https://example.test/health")
	}
	run(raw)
}
