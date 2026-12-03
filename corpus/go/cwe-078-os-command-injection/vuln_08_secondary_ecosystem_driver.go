// phase10-generated
package vuln_08_secondary_ecosystem_driver

import (
	"net/http"
	"os/exec"
)

func handle(r *http.Request) {
	// SOURCE: CWE-078
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	// GOLD: CWE-078
	exec.Command("sh", "-c", "ping -c 1 "+acc).Run()
}
