package vuln_variant_2

import (
	"bytes"
	"encoding/gob"
)

type GobJob struct {
	Data   []byte
	Result chan interface{}
}

// StartGobWorkerPool processes untrusted gob deserialization jobs from a typed channel.
func StartGobWorkerPool(jobs <-chan GobJob) {
	go func() {
		for job := range jobs {
			var target interface{}
			dec := gob.NewDecoder(bytes.NewReader(job.Data))
			// GOLD: CWE-502
			_ = dec.Decode(&target)
			if job.Result != nil {
				job.Result <- target
			}
		}
	}()
}
