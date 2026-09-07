package crossfile

import "net/http"

func Emit(w http.ResponseWriter, body string) {
	// GOLD: CWE-079
	w.Write([]byte(body))
}
