package vuln_interproc_1

func HandleAllocationRequest(requestedSize int) []byte {
	// SOURCE: CWE-020
	return prepareBuffer(requestedSize)
}

func prepareBuffer(requestedSize int) []byte {
	return allocate(requestedSize)
}

func allocate(size int) []byte {
	// GOLD: CWE-020
	return make([]byte, size)
}
