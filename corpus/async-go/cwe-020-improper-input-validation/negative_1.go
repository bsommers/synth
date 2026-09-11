package negative_1

const maxBufferSize = 1024 * 1024

type SafeAllocJob struct {
	Capacity int
	Result   chan []byte
}

// StartSafeAllocWorkerPool validates buffer size limits before allocating memory.
func StartSafeAllocWorkerPool(jobs <-chan SafeAllocJob) {
	go func() {
		for job := range jobs {
			if job.Capacity <= 0 || job.Capacity > maxBufferSize {
				if job.Result != nil {
					job.Result <- nil
				}
				continue
			}
			buf := make([]byte, job.Capacity)
			if job.Result != nil {
				job.Result <- buf
			}
		}
	}()
}
