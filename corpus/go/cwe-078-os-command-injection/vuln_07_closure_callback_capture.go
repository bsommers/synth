// phase10-generated
package vuln_07_closure_callback_capture

import (
	"net/http"
	"os/exec"
)

func handle(r *http.Request) {
	// SOURCE: CWE-078
	raw := r.URL.Query().Get("q")
	run := func(value string) {
		// GOLD: CWE-078
		exec.Command("sh", "-c", "ping -c 1 "+value).Run()
	}
	run(raw)
}
