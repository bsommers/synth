package vuln_variant_1

import (
	"net/http"
)

// AsyncFetchURL sends an outbound HTTP request inside a concurrent goroutine closure.
func AsyncFetchURL(targetURL string) <-chan *http.Response {
	out := make(chan *http.Response, 1)
	go func() {
		defer close(out)
		// GOLD: CWE-918
		resp, err := http.Get(targetURL)
		if err == nil {
			out <- resp
		}
	}()
	return out
}
