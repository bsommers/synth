package crossfile

import "io"

type CompileJob struct {
	Source string
	Data   interface{}
	Out    io.Writer
	Done   chan error
}

// EnqueueTemplate accepts untrusted template source and forwards it to the worker.
func EnqueueTemplate(jobs chan<- CompileJob, out io.Writer, userSource string, data interface{}) <-chan error {
	done := make(chan error, 1)
	// SOURCE: CWE-094
	jobs <- CompileJob{Source: userSource, Data: data, Out: out, Done: done}
	return done
}
