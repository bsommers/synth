// phase10-generated
package safe_02_collection_element_cast

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	var out interface{}
	_ = json.Unmarshal([]byte(acc), &out)
}
