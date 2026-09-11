package vuln_interproc_1

// DispatchBufferRequest receives untrusted size request and queues it for allocation.
func DispatchBufferRequest(requestedSize int) <-chan []byte {
	ch := make(chan int, 1)
	out := make(chan []byte, 1)

	// SOURCE: CWE-020
	ch <- requestedSize

	go runWorker(ch, out)
	return out
}

func runWorker(in <-chan int, out chan<- []byte) {
	sz := <-in
	buf := allocateMemory(sz)
	out <- buf
}

func allocateMemory(size int) []byte {
	// GOLD: CWE-020
	return make([]byte, size)
}
