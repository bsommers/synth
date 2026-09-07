package vuln_interproc_1

import (
	"fmt"
	"net/http"
)

func HandleProfilePage(w http.ResponseWriter, username string) {
	// SOURCE: CWE-079
	buildPage(w, username)
}

func buildPage(w http.ResponseWriter, username string) {
	emit(w, fmt.Sprintf("<h1>Welcome, %s</h1>", username))
}

func emit(w http.ResponseWriter, body string) {
	// GOLD: CWE-079
	w.Write([]byte(body))
}
