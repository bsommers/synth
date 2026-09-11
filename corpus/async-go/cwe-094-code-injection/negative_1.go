package negative_1

import (
	"io"
	"text/template"
)

var fixedTemplate = template.Must(template.New("safe").Parse("Hello, {{.Name}}!"))

type SafeTemplateJob struct {
	Data interface{}
	Out  io.Writer
	Done chan error
}

// StartSafeTemplateWorkerPool executes a pre-compiled static template safely.
func StartSafeTemplateWorkerPool(jobs <-chan SafeTemplateJob) {
	go func() {
		for job := range jobs {
			err := fixedTemplate.Execute(job.Out, job.Data)
			if job.Done != nil {
				job.Done <- err
			}
		}
	}()
}
