package negative_interproc_1

import (
	"errors"
	"math"
)

func HandleAllocationRequest(itemCount uint32, itemSize uint32) ([]byte, error) {
	return checkAndPrepare(itemCount, itemSize)
}

// Sanitizer lives here, one hop before the sink: a product that would wrap is rejected before the
// arithmetic runs. The sink below is byte-identical to the vulnerable one — that is the point.
func checkAndPrepare(itemCount uint32, itemSize uint32) ([]byte, error) {
	if itemSize != 0 && itemCount > math.MaxUint32/itemSize {
		return nil, errors.New("allocation size would overflow")
	}
	return allocateBatch(itemCount, itemSize), nil
}

func allocateBatch(itemCount uint32, itemSize uint32) []byte {
	total := itemCount * itemSize
	return make([]byte, total)
}
