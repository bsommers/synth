// phase10-generated
package safe_08_parameterized_driver_api

import (
	"net/http"
	"os"
	"path/filepath"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	_ = os.WriteFile(filepath.Join("/var/uploads", filepath.Base(acc)), []byte("x"), 0644)
}
