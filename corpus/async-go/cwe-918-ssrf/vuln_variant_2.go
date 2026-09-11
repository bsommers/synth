package vuln_variant_2

import (
	"net/http"
)

type WebhookJob struct {
	TargetURL string
	Result    chan *http.Response
}

// StartWebhookWorkerPool executes outbound HTTP requests from a typed channel.
func StartWebhookWorkerPool(jobs <-chan WebhookJob) {
	go func() {
		for job := range jobs {
			// GOLD: CWE-918
			resp, err := http.Get(job.TargetURL)
			if err == nil && job.Result != nil {
				job.Result <- resp
			}
		}
	}()
}
