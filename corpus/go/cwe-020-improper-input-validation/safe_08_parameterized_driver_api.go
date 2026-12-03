// phase10-generated
package safe_08_parameterized_driver_api

import (
	"net/http"
	"strconv"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	n, _ := strconv.Atoi(acc)
	if n < 0 || n > 64 { n = 0 }
	buf := make([]byte, n)
	_ = buf
}
