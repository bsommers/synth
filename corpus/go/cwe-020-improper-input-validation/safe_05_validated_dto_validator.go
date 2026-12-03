// phase10-generated
package safe_05_validated_dto_validator

import (
	"net/http"
	"strconv"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	n, _ := strconv.Atoi(item.Q)
	if n < 0 || n > 64 { n = 0 }
	buf := make([]byte, n)
	_ = buf
}
