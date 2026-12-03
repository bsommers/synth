// phase10-generated
package safe_01_direct_sanitizer

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	var out interface{}
	_ = json.Unmarshal([]byte(raw), &out)
}
