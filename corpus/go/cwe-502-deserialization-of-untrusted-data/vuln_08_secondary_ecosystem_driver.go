// phase10-generated
package vuln_08_secondary_ecosystem_driver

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
	select {
	default:
		acc = raw
	}
	_, _ = json.Marshal(acc)
	var out interface{}
	// GOLD: CWE-502
	_ = gob.NewDecoder(strings.NewReader(acc)).Decode(&out)
}
