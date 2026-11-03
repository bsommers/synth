package negative_2

import (
	"html"
	"net/http"
	"net/url"
)

func RenderSafeBookmark(w http.ResponseWriter, rawURL, rawLabel string) {
	u, err := url.Parse(rawURL)
	if err != nil || (u.Scheme != "https" && u.Scheme != "http") || u.Host == "" {
		http.Error(w, "invalid URL", http.StatusBadRequest)
		return
	}
	safeHref := html.EscapeString(u.String())
	safeLabel := html.EscapeString(rawLabel)
	_, _ = w.Write([]byte(`<a href="` + safeHref + `">` + safeLabel + `</a>`))
}
