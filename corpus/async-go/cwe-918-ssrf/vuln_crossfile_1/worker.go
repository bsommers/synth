package crossfile

import "net/http"

// ProcessFetchJobs reads fetch jobs from the channel and issues outbound HTTP requests.
func ProcessFetchJobs(jobs <-chan FetchJob) {
	for job := range jobs {
		// GOLD: CWE-918
		resp, err := http.Get(job.TargetURL)
		if err == nil && job.Done != nil {
			job.Done <- resp
		}
	}
}
