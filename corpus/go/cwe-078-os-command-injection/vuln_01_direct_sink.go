// phase10-generated
package vuln_01_direct_sink

import (
	"net/http"
	"os/exec"
)

func handle(r *http.Request) {
	// SOURCE: CWE-078
	raw := r.URL.Query().Get("q")
	// GOLD: CWE-078
	exec.Command("sh", "-c", "ping -c 1 "+raw).Run()
}
