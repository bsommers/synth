package crossfile

import "text/template"

// ProcessTemplateJobs compiles template source strings and renders them to the destination.
func ProcessTemplateJobs(jobs <-chan CompileJob) {
	for job := range jobs {
		// GOLD: CWE-094
		tmpl, err := template.New("cross").Parse(job.Source)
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
}
