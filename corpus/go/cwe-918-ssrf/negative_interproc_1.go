package negative_interproc_1

import (
	"errors"
	"io"
	"net/http"
	"net/url"
)

var allowedHosts = map[string]bool{"images.example.com": true, "cdn.example.com": true}

func HandlePreviewRequest(userSuppliedURL string) (io.ReadCloser, error) {
	return checkAndFetch(userSuppliedURL)
}

// Sanitizer lives here, one hop before the sink: a host outside the allowlist never reaches it.
func checkAndFetch(target string) (io.ReadCloser, error) {
	parsed, err := url.Parse(target)
	if err != nil || !allowedHosts[parsed.Hostname()] {
		return nil, errors.New("host not permitted")
	}
	return fetch(target)
}

func fetch(rawURL string) (io.ReadCloser, error) {
	resp, err := http.Get(rawURL)
	if err != nil {
		return nil, err
	}
	return resp.Body, nil
}
