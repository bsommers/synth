package vuln_variant_2

import (
	"io"
)

type RenderJob struct {
	Message string
	Writer  io.Writer
}

// StartRenderWorkerPool runs an async worker processing unescaped HTML fragments over a channel.
func StartRenderWorkerPool(jobs <-chan RenderJob) {
	go func() {
		for job := range jobs {
			html := "<p>Notification: " + job.Message + "</p>"
			// GOLD: CWE-079
			job.Writer.Write([]byte(html))
		}
	}()
}
