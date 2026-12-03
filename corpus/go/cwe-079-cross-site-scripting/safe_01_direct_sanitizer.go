// phase10-generated
package safe_01_direct_sanitizer

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	page := template.HTMLEscapeString(raw)
	_ = page
}
