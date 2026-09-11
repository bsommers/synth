package crossfile

import (
	"fmt"
	"io"
)

type RenderTask struct {
	Fragment string
	Writer   io.Writer
	Done     chan struct{}
}

// EnqueueRender creates unescaped HTML from untrusted input and sends it to the worker.
func EnqueueRender(tasks chan<- RenderTask, out io.Writer, rawInput string) <-chan struct{} {
	done := make(chan struct{})
	// SOURCE: CWE-079
	html := fmt.Sprintf("<div class='profile'>%s</div>", rawInput)
	tasks <- RenderTask{Fragment: html, Writer: out, Done: done}
	return done
}
