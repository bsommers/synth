// phase10-generated
package safe_07_allowlist_closure_guard

import (
	"net/http"
	"os/exec"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		if value != "127.0.0.1" {
			return
		}
		exec.Command("ping", "-c", "1", value).Run()
	}
	run(raw)
}
