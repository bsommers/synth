// phase10-generated
package safe_02_collection_element_cast

import (
	"net/http"
	"strconv"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	n, _ := strconv.Atoi(acc)
	if n < 0 || n > 64 { n = 0 }
	buf := make([]byte, n)
	_ = buf
}
