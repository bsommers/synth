package vuln_variant_1

// AsyncAllocateBuffer allocates a buffer asynchronously inside a goroutine closure without size validation.
func AsyncAllocateBuffer(requestedSize int) <-chan []byte {
	out := make(chan []byte, 1)
	go func() {
		defer close(out)
		// GOLD: CWE-020
		buf := make([]byte, requestedSize)
		out <- buf
	}()
	return out
}
