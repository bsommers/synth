// phase10-generated
package safe_01_direct_sanitizer

import (
	"net/http"
	"os/exec"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	if raw != "127.0.0.1" {
		return
	}
	exec.Command("ping", "-c", "1", raw).Run()
}
