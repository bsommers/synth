// phase10-generated
package safe_06_cross_file_sanitizer_wrapper

import (
	"net/http"
	"os/exec"
)

func entry(r *http.Request) {
	raw := r.URL.Query().Get("q")
	mid(raw)
}
func mid(value string) {
	sink(value)
}
func sink(value string) {
	if value != "127.0.0.1" {
		return
	}
	exec.Command("ping", "-c", "1", value).Run()
}
