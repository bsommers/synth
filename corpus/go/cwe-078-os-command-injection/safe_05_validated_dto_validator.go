// phase10-generated
package safe_05_validated_dto_validator

import (
	"net/http"
	"os/exec"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	if item.Q != "127.0.0.1" {
		return
	}
	exec.Command("ping", "-c", "1", item.Q).Run()
}
