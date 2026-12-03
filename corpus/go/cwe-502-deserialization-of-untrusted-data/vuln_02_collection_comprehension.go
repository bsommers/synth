// phase10-generated
package vuln_02_collection_comprehension

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	// SOURCE: CWE-502
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	var out interface{}
	// GOLD: CWE-502
	_ = gob.NewDecoder(strings.NewReader(acc)).Decode(&out)
}
