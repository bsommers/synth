// phase10-generated
package safe_01_direct_sanitizer

import (
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	_, _ = http.Get("https://example.test/health")
}
