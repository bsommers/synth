// phase10-generated
package vuln_03_class_field_lifecycle

import (
	"net/http"
	"os/exec"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	// SOURCE: CWE-078
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	// GOLD: CWE-078
	exec.Command("sh", "-c", "ping -c 1 "+b.saved).Run()
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
