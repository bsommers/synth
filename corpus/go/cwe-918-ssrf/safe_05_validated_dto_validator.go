// phase10-generated
package safe_05_validated_dto_validator

import (
	"net/http"
	"strings"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	_, _ = http.Get("https://example.test/health")
}
