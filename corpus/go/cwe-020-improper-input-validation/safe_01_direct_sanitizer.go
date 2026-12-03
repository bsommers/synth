// phase10-generated
package safe_01_direct_sanitizer

import (
	"net/http"
	"strconv"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	n, _ := strconv.Atoi(raw)
	if n < 0 || n > 64 { n = 0 }
	buf := make([]byte, n)
	_ = buf
}
