// phase10-generated
package vuln_06_cross_file_reexport_chain

import (
	"net/http"
	"os/exec"
)

func entry(r *http.Request) {
	// SOURCE: CWE-078
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	// GOLD: CWE-078
	exec.Command("sh", "-c", "ping -c 1 "+value).Run()
}
