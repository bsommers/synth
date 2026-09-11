package crossfile

import "net/http"

type FetchJob struct {
	TargetURL string
	Done      chan *http.Response
}

// EnqueueFetchJob submits untrusted target URL to the asynchronous fetch worker.
func EnqueueFetchJob(jobs chan<- FetchJob, targetURL string) <-chan *http.Response {
	done := make(chan *http.Response, 1)
	// SOURCE: CWE-918
	jobs <- FetchJob{TargetURL: targetURL, Done: done}
	return done
}
