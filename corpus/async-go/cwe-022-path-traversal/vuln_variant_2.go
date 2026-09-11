package vuln_variant_2

import (
	"os"
	"path/filepath"
)

type FileJob struct {
	UserPath string
	Result   chan []byte
}

// StartFileWorkerPool runs a background worker processing file retrieval jobs over a channel.
func StartFileWorkerPool(baseDir string, jobs <-chan FileJob) {
	go func() {
		for job := range jobs {
			fullPath := filepath.Join(baseDir, job.UserPath)
			// GOLD: CWE-022
			data, _ := os.ReadFile(fullPath)
			if job.Result != nil {
				job.Result <- data
			}
		}
	}()
}
