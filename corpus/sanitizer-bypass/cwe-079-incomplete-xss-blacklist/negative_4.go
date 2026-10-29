package sample

import (
	"html"
	"net/http"
)

func RenderGreetingSafe(w http.ResponseWriter, r *http.Request) {
	name := html.EscapeString(r.URL.Query().Get("name"))
	body := "<h1>Hello " + name + "</h1>"
	w.Header().Set("Content-Type", "text/html; charset=utf-8")
	w.Write([]byte(body))
}
