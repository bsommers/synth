package crossfile

import (
	"fmt"
	"net/http"
)

func HandleProfilePage(w http.ResponseWriter, username string) {
	body := fmt.Sprintf("<h1>Welcome, %s</h1>", username)
	Emit(w, body)
}
