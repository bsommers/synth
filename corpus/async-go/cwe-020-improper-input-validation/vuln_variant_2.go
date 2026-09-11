package vuln_variant_2

type AllocJob struct {
	Capacity int
	Result   chan []byte
}

// StartAllocWorkerPool runs an async worker processing buffer allocation jobs over a channel.
func StartAllocWorkerPool(jobs <-chan AllocJob) {
	go func() {
		for job := range jobs {
			// GOLD: CWE-020
			buf := make([]byte, job.Capacity)
			if job.Result != nil {
				job.Result <- buf
			}
		}
	}()
}
