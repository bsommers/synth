// phase10-generated
package safe_04_safe_implementer_dispatch

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func run(value string) {
	var out interface{}
	_ = json.Unmarshal([]byte(value), &out)
}
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
