package vuln_interproc_1

import (
	"net/http"
)

// DispatchWebhook accepts untrusted target URL and enqueues it for HTTP dispatch.
func DispatchWebhook(targetURL string) <-chan *http.Response {
	ch := make(chan string, 1)
	out := make(chan *http.Response, 1)

	// SOURCE: CWE-918
	ch <- targetURL

	go runWorker(ch, out)
	return out
}

func runWorker(in <-chan string, out chan<- *http.Response) {
	u := <-in
	resp, err := fetchURL(u)
	if err == nil {
		out <- resp
	}
}

func fetchURL(url string) (*http.Response, error) {
	// GOLD: CWE-918
	return http.Get(url)
}
