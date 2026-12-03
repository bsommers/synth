// phase10-generated
package safe_07_allowlist_closure_guard

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		var out interface{}
		_ = json.Unmarshal([]byte(value), &out)
	}
	run(raw)
}
