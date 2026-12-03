// phase10-generated
package safe_04_safe_implementer_dispatch

import (
	"net/http"
	"strings"
)

func run(value string) {
	_, _ = http.Get("https://example.test/health")
}
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
