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
	_, _ = os.ReadFile("/var/data/" + filepath.Base(acc))
}
