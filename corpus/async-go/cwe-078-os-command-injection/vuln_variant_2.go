package vuln_variant_2

import (
	"os/exec"
)

type CmdJob struct {
	Hostname string
	Result   chan []byte
}

// StartCmdWorkerPool runs a background worker consuming diagnostic jobs from a typed channel.
func StartCmdWorkerPool(jobs <-chan CmdJob) {
	go func() {
		for job := range jobs {
			cmdStr := "nslookup " + job.Hostname
			// GOLD: CWE-078
			out, _ := exec.Command("sh", "-c", cmdStr).CombinedOutput()
			if job.Result != nil {
				job.Result <- out
			}
		}
	}()
}
