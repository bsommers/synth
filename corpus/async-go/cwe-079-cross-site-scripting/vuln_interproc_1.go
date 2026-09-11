package vuln_interproc_1

import (
	"fmt"
	"io"
)

// DispatchCommentRender receives user comment and passes it into the rendering pipeline.
func DispatchCommentRender(w io.Writer, userComment string) <-chan struct{} {
	ch := make(chan string, 1)
	done := make(chan struct{})

	// SOURCE: CWE-079
	payload := fmt.Sprintf("<li>%s</li>", userComment)
	ch <- payload

	go runWorker(w, ch, done)
	return done
}

func runWorker(w io.Writer, in <-chan string, done chan<- struct{}) {
	defer close(done)
	content := <-in
	renderPayload(w, content)
}

func renderPayload(w io.Writer, fragment string) {
	// GOLD: CWE-079
	w.Write([]byte(fragment))
}
