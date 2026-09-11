package crossfile

type DecodeJob struct {
	Payload []byte
	Done    chan interface{}
}

// EnqueueDecodeJob enqueues untrusted bytes into the decoding channel.
func EnqueueDecodeJob(jobs chan<- DecodeJob, rawBytes []byte) <-chan interface{} {
	done := make(chan interface{}, 1)
	// SOURCE: CWE-502
	jobs <- DecodeJob{Payload: rawBytes, Done: done}
	return done
}
