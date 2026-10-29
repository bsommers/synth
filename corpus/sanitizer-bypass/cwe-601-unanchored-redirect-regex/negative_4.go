package sample

import (
	"net/http"
	"net/url"
)

var allowedHosts = map[string]bool{"example.com": true}

func RedirectAfterLoginSafe(w http.ResponseWriter, r *http.Request) {
	u, err := url.Parse(r.URL.Query().Get("next"))
	if err != nil || u.Scheme != "https" || !allowedHosts[u.Hostname()] {
		http.Error(w, "invalid redirect", http.StatusBadRequest)
		return
	}
	http.Redirect(w, r, u.String(), http.StatusFound)
}
