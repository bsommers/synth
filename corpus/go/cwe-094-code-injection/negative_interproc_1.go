package negative_interproc_1

import (
	"errors"
	"io"
	"text/template"
)

// A fixed set of server-authored templates; user input selects one but never supplies one.
var approvedTemplates = map[string]string{
	"greeting": "<p>Hello, {{.Name}}</p>",
	"farewell": "<p>Goodbye, {{.Name}}</p>",
}

func HandleTemplateRequest(w io.Writer, requestedName string, data interface{}) error {
	return resolveAndRender(w, requestedName, data)
}

// Sanitizer lives here, one hop before the sink: the name is resolved against a fixed table, so
// only server-authored source can reach the parser.
func resolveAndRender(w io.Writer, requestedName string, data interface{}) error {
	source, ok := approvedTemplates[requestedName]
	if !ok {
		return errors.New("unknown template")
	}
	return render(w, source, data)
}

func render(w io.Writer, source string, data interface{}) error {
	tmpl, err := template.New("approved").Parse(source)
	if err != nil {
		return err
	}
	return tmpl.Execute(w, data)
}
