// phase10-generated
package safe_04_safe_implementer_dispatch

import (
	"net/http"
	"os"
	"path/filepath"
)

func run(value string) {
	_, _ = os.ReadFile("/var/data/" + filepath.Base(value))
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
