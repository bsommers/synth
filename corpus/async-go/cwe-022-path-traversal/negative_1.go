package negative_1

import (
	"os"
	"path/filepath"
	"strings"
)

type SafeFileJob struct {
	UserPath string
	Result   chan []byte
}

// StartSafeFileWorkerPool safely sanitizes relative paths before reading from disk.
func StartSafeFileWorkerPool(baseDir string, jobs <-chan SafeFileJob) {
	cleanBase := filepath.Clean(baseDir)
	go func() {
		for job := range jobs {
			target := filepath.Clean(filepath.Join(cleanBase, job.UserPath))
			if !strings.HasPrefix(target, cleanBase+string(filepath.Separator)) && target != cleanBase {
				if job.Result != nil {
					job.Result <- nil
				}
				continue
			}
			data, _ := os.ReadFile(target)
			if job.Result != nil {
				job.Result <- data
			}
		}
	}()
}
