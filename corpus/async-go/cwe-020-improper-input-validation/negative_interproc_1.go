package negative_interproc_1

import (
	"errors"
)

const maxAllowedSize = 512 * 1024

// DispatchSafeBufferRequest enforces size limits prior to channel submission.
func DispatchSafeBufferRequest(requestedSize int) (<-chan []byte, error) {
	if requestedSize <= 0 || requestedSize > maxAllowedSize {
		return nil, errors.New("requested size out of bounds")
	}

	ch := make(chan int, 1)
	out := make(chan []byte, 1)
	ch <- requestedSize

	go runSafeWorker(ch, out)
	return out, nil
}

func runSafeWorker(in <-chan int, out chan<- []byte) {
	sz := <-in
	buf := allocateSafeMemory(sz)
	out <- buf
}

func allocateSafeMemory(size int) []byte {
	return make([]byte, size)
}
