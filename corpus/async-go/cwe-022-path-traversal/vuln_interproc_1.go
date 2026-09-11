package vuln_interproc_1

import (
	"os"
	"path/filepath"
)

// DispatchFileRequest receives untrusted filename and queues it for reading.
func DispatchFileRequest(baseDir, filename string) <-chan []byte {
	ch := make(chan string, 1)
	out := make(chan []byte, 1)

	// SOURCE: CWE-022
	targetPath := filepath.Join(baseDir, filename)
	ch <- targetPath

	go runWorker(ch, out)
	return out
}

func runWorker(in <-chan string, out chan<- []byte) {
	p := <-in
	data, _ := loadFile(p)
	out <- data
}

func loadFile(fullPath string) ([]byte, error) {
	// GOLD: CWE-022
	return os.ReadFile(fullPath)
}
