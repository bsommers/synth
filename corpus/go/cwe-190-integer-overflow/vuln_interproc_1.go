package vuln_interproc_1

func HandleAllocationRequest(itemCount uint32, itemSize uint32) []byte {
	// SOURCE: CWE-190
	return prepareBatch(itemCount, itemSize)
}

func prepareBatch(itemCount uint32, itemSize uint32) []byte {
	return allocateBatch(itemCount, itemSize)
}

func allocateBatch(itemCount uint32, itemSize uint32) []byte {
	// GOLD: CWE-190
	total := itemCount * itemSize
	return make([]byte, total)
}
