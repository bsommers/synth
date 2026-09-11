package negative_1

import (
	"html"
	"io"
)

type SafeRenderJob struct {
	Message string
	Writer  io.Writer
}

// StartSafeRenderWorkerPool runs a worker safely escaping HTML before writing to output.
func StartSafeRenderWorkerPool(jobs <-chan SafeRenderJob) {
	go func() {
		for job := range jobs {
			escaped := html.EscapeString(job.Message)
			out := "<p>Notification: " + escaped + "</p>"
			job.Writer.Write([]byte(out))
		}
	}()
}
