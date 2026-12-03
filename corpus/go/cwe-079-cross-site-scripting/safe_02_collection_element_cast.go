// phase10-generated
package safe_02_collection_element_cast

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	page := template.HTMLEscapeString(acc)
	_ = page
}
