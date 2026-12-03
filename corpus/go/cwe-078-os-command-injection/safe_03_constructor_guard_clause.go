// phase10-generated
package safe_03_constructor_guard_clause

import (
	"net/http"
	"os/exec"
)

type box struct{ saved string }
func (b *box) store(r *http.Request) {
	b.saved = r.URL.Query().Get("q")
}
func (b *box) run() {
	if b.saved != "127.0.0.1" {
		return
	}
	exec.Command("ping", "-c", "1", b.saved).Run()
}
func handle(r *http.Request) {
	b := &box{}
	b.store(r)
	b.run()
}
