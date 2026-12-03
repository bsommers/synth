// phase10-generated
package safe_02_collection_element_cast

import (
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	_, _ = http.Get("https://example.test/health")
}
