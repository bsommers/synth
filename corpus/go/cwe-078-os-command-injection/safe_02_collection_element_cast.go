// phase10-generated
package safe_02_collection_element_cast

import (
	"net/http"
	"os/exec"
)

func handle(r *http.Request) {
	raw := r.URL.Query().Get("q")
	acc := ""
	for _, ch := range raw {
		acc += string(ch)
	}
	if acc != "127.0.0.1" {
		return
	}
	exec.Command("ping", "-c", "1", acc).Run()
}
