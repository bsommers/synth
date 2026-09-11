package negative_1

import (
	"net/http"
	"net/url"
)

var allowedHosts = map[string]bool{
	"api.example.com":  true,
	"hook.example.com": true,
}

type SafeWebhookJob struct {
	TargetURL string
	Result    chan *http.Response
}

// StartSafeWebhookWorkerPool validates hostnames against an allowlist before issuing requests.
func StartSafeWebhookWorkerPool(jobs <-chan SafeWebhookJob) {
	go func() {
		for job := range jobs {
			u, err := url.Parse(job.TargetURL)
			if err != nil || !allowedHosts[u.Hostname()] {
				if job.Result != nil {
					job.Result <- nil
				}
				continue
			}
			resp, err := http.Get(job.TargetURL)
			if err == nil && job.Result != nil {
				job.Result <- resp
			}
		}
	}()
}
