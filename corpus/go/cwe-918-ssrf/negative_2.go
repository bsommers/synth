package negative_2

import (
	"errors"
	"io"
	"net/http"
	"net/url"
)

var allowedPartnerHosts = map[string]bool{
	"api.example.com":      true,
	"webhooks.example.org": true,
}

func FetchPartnerStatus(rawURL string) ([]byte, error) {
	parsed, err := url.Parse(rawURL)
	if err != nil || parsed.Scheme != "https" || !allowedPartnerHosts[parsed.Hostname()] {
		return nil, errors.New("disallowed outbound host")
	}
	safeURL := (&url.URL{
		Scheme: "https",
		Host:   parsed.Hostname(),
		Path:   parsed.Path,
	}).String()
	resp, err := http.Get(safeURL)
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	return io.ReadAll(io.LimitReader(resp.Body, 1<<20))
}
