package crossfile

import "path/filepath"

type PathJob struct {
	ResolvedPath string
	Done         chan []byte
}

// EnqueuePathJob resolves the path with untrusted user input and sends it to the worker.
func EnqueuePathJob(jobs chan<- PathJob, baseDir, filename string) <-chan []byte {
	done := make(chan []byte, 1)
	// SOURCE: CWE-022
	fullPath := filepath.Join(baseDir, filename)
	jobs <- PathJob{ResolvedPath: fullPath, Done: done}
	return done
}
