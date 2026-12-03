// phase10-generated
package safe_05_validated_dto_validator

import (
	"html/template"
	"net/http"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	page := template.HTMLEscapeString(item.Q)
	_ = page
}
