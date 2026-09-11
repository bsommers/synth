package negative_interproc_1

import (
	"fmt"
	"html"
	"io"
)

// DispatchSafeCommentRender escapes the comment before dispatching to the worker channel.
func DispatchSafeCommentRender(w io.Writer, userComment string) <-chan struct{} {
	ch := make(chan string, 1)
	done := make(chan struct{})

	safeText := html.EscapeString(userComment)
	payload := fmt.Sprintf("<li>%s</li>", safeText)
	ch <- payload

	go runSafeWorker(w, ch, done)
	return done
}

func runSafeWorker(w io.Writer, in <-chan string, done chan<- struct{}) {
	defer close(done)
	content := <-in
	renderSafePayload(w, content)
}

func renderSafePayload(w io.Writer, fragment string) {
	w.Write([]byte(fragment))
}
