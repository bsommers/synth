package vuln_interproc_1

import (
	"io"
	"text/template"
)

func HandleTemplateRequest(w io.Writer, userTemplateSource string, data interface{}) error {
	// SOURCE: CWE-094
	return compile(w, userTemplateSource, data)
}

func compile(w io.Writer, source string, data interface{}) error {
	return render(w, source, data)
}

func render(w io.Writer, source string, data interface{}) error {
	// GOLD: CWE-094
	tmpl, err := template.New("user").Parse(source)
	if err != nil {
		return err
	}
	return tmpl.Execute(w, data)
}
