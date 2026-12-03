// phase10-generated
package safe_04_safe_implementer_dispatch

import (
	"net/http"
	"strconv"
)

func run(value string) {
	n, _ := strconv.Atoi(value)
	if n < 0 || n > 64 { n = 0 }
	buf := make([]byte, n)
	_ = buf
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
