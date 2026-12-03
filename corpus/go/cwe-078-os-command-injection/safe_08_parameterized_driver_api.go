// phase10-generated
package safe_08_parameterized_driver_api

import (
	"net/http"
	"os/exec"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	select {
	default:
		acc = raw
	}
	exec.Command("ping", "-c", "1", "127.0.0.1").Run()
}
