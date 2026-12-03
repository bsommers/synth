// phase10-generated
package vuln_04_interface_dynamic_dispatch

import (
	"net/http"
	"strconv"
)

func run(value string) {
	n, _ := strconv.Atoi(value)
	buf := make([]byte, n)
	// GOLD: CWE-020
	_ = buf
}
func handle(r *http.Request) {
	// SOURCE: CWE-020
	raw := r.URL.Query().Get("q")
	switch raw {
	case "a":
		run(raw)
	default:
		run(raw)
	}
}
