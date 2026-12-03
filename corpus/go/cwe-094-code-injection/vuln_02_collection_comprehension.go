// phase10-generated
package vuln_02_collection_comprehension

import (
	"html/template"
	"net/http"
)

func handle(r *http.Request) {
	// SOURCE: CWE-094
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	// GOLD: CWE-094
	_, _ = template.New("x").Parse(acc)
}
