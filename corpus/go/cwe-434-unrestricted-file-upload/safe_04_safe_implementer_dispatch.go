// phase10-generated
package safe_04_safe_implementer_dispatch

import (
	"net/http"
	"os"
	"path/filepath"
)

func run(value string) {
	_ = os.WriteFile("/var/uploads/"+filepath.Base(value), []byte("x"), 0644)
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
