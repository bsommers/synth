// phase10-generated
package safe_05_validated_dto_validator

import (
	"net/http"
	"os"
	"path/filepath"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	_ = os.WriteFile("/var/uploads/"+filepath.Base(item.Q), []byte("x"), 0644)
}
