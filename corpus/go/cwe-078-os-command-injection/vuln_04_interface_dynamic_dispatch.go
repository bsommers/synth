// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"net/http"
	"os/exec"
)

func run(value string) {
	// GOLD: CWE-078
	exec.Command("sh", "-c", "ping -c 1 "+value).Run()
}
func handle(r *http.Request) {
	// SOURCE: CWE-078
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
