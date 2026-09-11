package negative_interproc_1

import (
	"errors"
	"net/http"
	"net/url"
)

var allowedDomains = map[string]bool{
	"trusted.example.com":  true,
	"hooks.example.com": true,
}

// DispatchSafeWebhook validates target domain before enqueuing to the worker.
func DispatchSafeWebhook(targetURL string) (<-chan *http.Response, error) {
	parsed, err := url.Parse(targetURL)
	if err != nil || !allowedDomains[parsed.Hostname()] {
		return nil, errors.New("untrusted host destination")
	}

	ch := make(chan string, 1)
	out := make(chan *http.Response, 1)
	ch <- targetURL

	go runSafeWorker(ch, out)
	return out, nil
}

func runSafeWorker(in <-chan string, out chan<- *http.Response) {
	u := <-in
	resp, err := fetchSafeURL(u)
	if err == nil {
		out <- resp
	}
}

func fetchSafeURL(url string) (*http.Response, error) {
	return http.Get(url)
}
