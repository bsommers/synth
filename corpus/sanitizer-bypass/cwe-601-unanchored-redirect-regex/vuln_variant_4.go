package sample

import (
	"net/http"
	"regexp"
)

var allowedRedirect = regexp.MustCompile(`^https://example\.com`)

func RedirectAfterLoginUnsafe(w http.ResponseWriter, r *http.Request) {
	next := r.URL.Query().Get("next")
	if !allowedRedirect.MatchString(next) {
		http.Error(w, "invalid redirect", http.StatusBadRequest)
		return
	}
	// GOLD: CWE-601
	http.Redirect(w, r, next, http.StatusFound)
}
