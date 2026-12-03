// phase10-generated
package safe_08_parameterized_driver_api

import (
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	_, _ = http.Get("https://example.test/health")
}
