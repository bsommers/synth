// phase10-generated
package vuln_01_direct_sink

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	// SOURCE: CWE-502
	raw := r.URL.Query().Get("q")
	var out interface{}
	// GOLD: CWE-502
	_ = gob.NewDecoder(strings.NewReader(raw)).Decode(&out)
}
