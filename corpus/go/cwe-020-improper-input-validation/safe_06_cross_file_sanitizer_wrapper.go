// phase10-generated
package safe_06_cross_file_sanitizer_wrapper

import (
	"net/http"
	"strconv"
)

func entry(r *http.Request) {
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	n, _ := strconv.Atoi(value)
	if n < 0 || n > 64 { n = 0 }
	buf := make([]byte, n)
	_ = buf
}
