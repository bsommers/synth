// phase10-generated
package vuln_05_dto_schema_entrypoint

import (
	"net/http"
	"os/exec"
)

type queryDto struct{ Q string }
func handle(r *http.Request) {
	// SOURCE: CWE-078
	raw := r.URL.Query().Get("q")
	item := queryDto{Q: raw}
	// GOLD: CWE-078
	exec.Command("sh", "-c", "ping -c 1 "+item.Q).Run()
}
