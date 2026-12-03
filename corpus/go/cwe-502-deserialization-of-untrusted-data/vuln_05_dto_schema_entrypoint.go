// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-502
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	var out interface{}
	// GOLD: CWE-502
	_ = gob.NewDecoder(strings.NewReader(item.Q)).Decode(&out)
}
