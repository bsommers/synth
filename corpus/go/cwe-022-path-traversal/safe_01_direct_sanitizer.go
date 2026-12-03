// phase10-generated
package safe_01_direct_sanitizer

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	_, _ = os.ReadFile("/var/data/" + filepath.Base(raw))
}
