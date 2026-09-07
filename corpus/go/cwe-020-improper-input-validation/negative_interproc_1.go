package negative_interproc_1

import "errors"

const maxBuffer = 1 << 20

func HandleAllocationRequest(requestedSize int) ([]byte, error) {
	return checkAndPrepare(requestedSize)
}

// Sanitizer lives here, one hop before the sink: an out-of-range size never reaches make().
func checkAndPrepare(requestedSize int) ([]byte, error) {
	if requestedSize <= 0 || requestedSize > maxBuffer {
		return nil, errors.New("requested size out of range")
	}
	return allocate(requestedSize), nil
}

func allocate(size int) []byte {
	return make([]byte, size)
}
