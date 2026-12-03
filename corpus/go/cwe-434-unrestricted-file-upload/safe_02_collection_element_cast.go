// phase10-generated
package safe_02_collection_element_cast

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	_ = os.WriteFile("/var/uploads/"+filepath.Base(acc), []byte("x"), 0644)
}
