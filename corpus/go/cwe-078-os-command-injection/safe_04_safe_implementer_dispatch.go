// phase10-generated
package safe_04_safe_implementer_dispatch

import (
	"net/http"
	"os/exec"
)

func run(value string) {
	if value != "127.0.0.1" {
		return
	}
	exec.Command("ping", "-c", "1", value).Run()
}
func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
