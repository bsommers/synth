package crossfile

type BufferTask struct {
	Capacity int
	Done     chan []byte
}

// EnqueueBufferRequest sends the untrusted requested capacity to the worker channel.
func EnqueueBufferRequest(tasks chan<- BufferTask, requestedSize int) <-chan []byte {
	done := make(chan []byte, 1)
	// SOURCE: CWE-020
	tasks <- BufferTask{Capacity: requestedSize, Done: done}
	return done
}
