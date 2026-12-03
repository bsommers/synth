// phase10-generated
package safe_07_allowlist_closure_guard

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		_, _ = os.ReadFile("/var/data/" + filepath.Base(value))
	}
	run(raw)
}
