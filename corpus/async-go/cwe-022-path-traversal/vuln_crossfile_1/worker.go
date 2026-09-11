package crossfile

import "os"

// ProcessPathJobs reads path jobs from the channel and reads the file.
func ProcessPathJobs(jobs <-chan PathJob) {
	for job := range jobs {
		// GOLD: CWE-022
		data, _ := os.ReadFile(job.ResolvedPath)
		if job.Done != nil {
			job.Done <- data
		}
	}
}
