package negative_interproc_1

import (
	"fmt"
	"html"
	"net/http"
)

func HandleProfilePage(w http.ResponseWriter, username string) {
	escapeAndBuild(w, username)
}

// Sanitizer lives here, one hop before the sink: markup is neutralized before composition.
func escapeAndBuild(w http.ResponseWriter, username string) {
	safeName := html.EscapeString(username)
	emit(w, fmt.Sprintf("<h1>Welcome, %s</h1>", safeName))
}

func emit(w http.ResponseWriter, body string) {
	w.Write([]byte(body))
}
