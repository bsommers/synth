package negative_1

import (
	"os/exec"
)

type SafeCmdJob struct {
	Host   string
	Result chan []byte
}

// StartSafeWorkerPool executes commands with parameterized argument vectors over a channel.
func StartSafeWorkerPool(jobs <-chan SafeCmdJob) {
	go func() {
		for job := range jobs {
			out, _ := exec.Command("ping", "-c", "1", job.Host).CombinedOutput()
			if job.Result != nil {
				job.Result <- out
			}
		}
	}()
}
