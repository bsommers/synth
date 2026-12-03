// phase10-generated
package safe_05_validated_dto_validator

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	var out interface{}
	_ = json.Unmarshal([]byte(item.Q), &out)
}
