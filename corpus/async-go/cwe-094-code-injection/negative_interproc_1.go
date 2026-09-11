package negative_interproc_1

import (
	"errors"
	"io"
	"text/template"
)

var allowedTemplates = map[string]*template.Template{
	"greeting": template.Must(template.New("greeting").Parse("Hello, {{.Name}}!")),
	"farewell": template.Must(template.New("farewell").Parse("Goodbye, {{.Name}}!")),
}

// DispatchSafeTemplateRequest resolves a pre-compiled template by identifier rather than parsing raw source.
func DispatchSafeTemplateRequest(w io.Writer, templateID string, data interface{}) (<-chan error, error) {
	tmpl, exists := allowedTemplates[templateID]
	if !exists {
		return nil, errors.New("template not found in allowlist")
	}

	ch := make(chan *template.Template, 1)
	errChan := make(chan error, 1)
	ch <- tmpl

	go runSafeWorker(w, ch, data, errChan)
	return errChan, nil
}

func runSafeWorker(w io.Writer, in <-chan *template.Template, data interface{}, errChan chan<- error) {
	t := <-in
	errChan <- t.Execute(w, data)
}
