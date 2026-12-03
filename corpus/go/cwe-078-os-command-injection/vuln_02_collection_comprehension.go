// phase10-generated
package vuln_02_collection_comprehension

import (
	"net/http"
	"os/exec"
)

func handle(r *http.Request) {
	// SOURCE: CWE-078
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	// GOLD: CWE-078
	exec.Command("sh", "-c", "ping -c 1 "+acc).Run()
}
