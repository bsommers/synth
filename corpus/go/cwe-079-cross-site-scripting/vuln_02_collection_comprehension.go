// phase10-generated
package vuln_02_collection_comprehension

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-079
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	page := "<div>" + acc + "</div>"
	// GOLD: CWE-079
	_ = page
}
