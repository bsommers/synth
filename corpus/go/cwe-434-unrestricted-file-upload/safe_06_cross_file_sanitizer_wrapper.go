// phase10-generated
package safe_06_cross_file_sanitizer_wrapper

import (
	"net/http"
	"os"
	"path/filepath"
)

func entry(r *http.Request) {
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	_ = os.WriteFile("/var/uploads/"+filepath.Base(value), []byte("x"), 0644)
}
