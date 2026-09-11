package negative_1

import (
	"encoding/json"
)

type SafeJSONJob struct {
	Data   []byte
	Result chan map[string]interface{}
}

// StartSafeJSONWorkerPool safely parses JSON payloads from untrusted data streams.
func StartSafeJSONWorkerPool(jobs <-chan SafeJSONJob) {
	go func() {
		for job := range jobs {
			var result map[string]interface{}
			_ = json.Unmarshal(job.Data, &result)
			if job.Result != nil {
				job.Result <- result
			}
		}
	}()
}
