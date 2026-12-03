// phase10-generated
package safe_08_parameterized_driver_api

import (
	"encoding/gob"
	"encoding/json"
	"net/http"
	"strings"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	var out interface{}
	_ = json.Unmarshal([]byte(acc), &out)
}
