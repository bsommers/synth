// phase10-generated
package vuln_07_closure_callback_capture

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	// SOURCE: CWE-502
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		var out interface{}
		// GOLD: CWE-502
		_ = gob.NewDecoder(strings.NewReader(value)).Decode(&out)
	}
	run(raw)
}
