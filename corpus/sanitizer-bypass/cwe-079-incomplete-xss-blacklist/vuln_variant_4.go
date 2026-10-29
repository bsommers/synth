package sample

import (
	"net/http"
	"strings"
)

func RenderGreetingUnsafe(w http.ResponseWriter, r *http.Request) {
	name := strings.ReplaceAll(r.URL.Query().Get("name"), "<script>", "")
	body := "<h1>Hello " + name + "</h1>"
	w.Header().Set("Content-Type", "text/html; charset=utf-8")
	// GOLD: CWE-079
	w.Write([]byte(body))
}
