// phase10-generated
package safe_01_direct_sanitizer

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	_ = os.WriteFile("/var/uploads/"+filepath.Base(raw), []byte("x"), 0644)
}
