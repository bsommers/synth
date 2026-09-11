package crossfile

import (
	"bytes"
	"encoding/gob"
)

// ProcessDecodeJobs reads raw bytes from the channel and deserializes with gob.
func ProcessDecodeJobs(jobs <-chan DecodeJob) {
	for job := range jobs {
		var obj interface{}
		dec := gob.NewDecoder(bytes.NewReader(job.Payload))
		// GOLD: CWE-502
		_ = dec.Decode(&obj)
		if job.Done != nil {
			job.Done <- obj
		}
	}
}
