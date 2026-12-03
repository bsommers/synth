// phase10-generated
package safe_07_allowlist_closure_guard

import (
	"net/http"
	"strconv"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		n, _ := strconv.Atoi(value)
		if n < 0 || n > 64 { n = 0 }
		buf := make([]byte, n)
		_ = buf
	}
	run(raw)
}
