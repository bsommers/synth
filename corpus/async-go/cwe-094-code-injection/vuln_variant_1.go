package vuln_variant_1

import (
	"io"
	"text/template"
)

// AsyncRenderTemplate compiles and executes an untrusted template in a goroutine closure.
func AsyncRenderTemplate(w io.Writer, userTemplate string, data interface{}) <-chan error {
	errChan := make(chan error, 1)
	go func() {
		defer close(errChan)
		// GOLD: CWE-094
		tmpl, err := template.New("dynamic").Parse(userTemplate)
		if err != nil {
			errChan <- err
			return
		}
		errChan <- tmpl.Execute(w, data)
	}()
	return errChan
}
