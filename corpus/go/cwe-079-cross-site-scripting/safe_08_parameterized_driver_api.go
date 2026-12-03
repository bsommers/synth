// phase10-generated
package safe_08_parameterized_driver_api

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	page := template.HTMLEscapeString(acc)
	_ = page
}
