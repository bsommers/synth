package vuln_interproc_1

import (
	"io"
	"text/template"
)

// DispatchTemplateRequest accepts untrusted template source and dispatches to the compilation pipeline.
func DispatchTemplateRequest(w io.Writer, userSource string, data interface{}) <-chan error {
	ch := make(chan string, 1)
	errChan := make(chan error, 1)

	// SOURCE: CWE-094
	ch <- userSource

	go runWorker(w, ch, data, errChan)
	return errChan
}

func runWorker(w io.Writer, in <-chan string, data interface{}, errChan chan<- error) {
	src := <-in
	tmpl, err := compileTemplate(src)
	if err != nil {
		errChan <- err
		return
	}
	errChan <- tmpl.Execute(w, data)
}

func compileTemplate(source string) (*template.Template, error) {
	// GOLD: CWE-094
	return template.New("audit").Parse(source)
}
