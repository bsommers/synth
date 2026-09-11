package vuln_variant_2

import (
	"io"
	"text/template"
)

type TemplateJob struct {
	Source string
	Data   interface{}
	Out    io.Writer
	Done   chan error
}

// StartTemplateWorkerPool compiles untrusted template strings consumed from a typed channel.
func StartTemplateWorkerPool(jobs <-chan TemplateJob) {
	go func() {
		for job := range jobs {
			// GOLD: CWE-094
			tmpl, err := template.New("worker").Parse(job.Source)
			if err != nil {
				if job.Done != nil {
					job.Done <- err
				}
				continue
			}
			execErr := tmpl.Execute(job.Out, job.Data)
			if job.Done != nil {
				job.Done <- execErr
			}
		}
	}()
}
