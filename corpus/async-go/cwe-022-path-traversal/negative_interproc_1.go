package negative_interproc_1

import (
	"os"
	"path/filepath"
)

// DispatchSafeFileRequest sanitizes the path using filepath.Base before queuing.
func DispatchSafeFileRequest(baseDir, filename string) <-chan []byte {
	ch := make(chan string, 1)
	out := make(chan []byte, 1)

	safeFilename := filepath.Base(filename)
	targetPath := filepath.Join(baseDir, safeFilename)
	ch <- targetPath

	go runSafeWorker(ch, out)
	return out
}

func runSafeWorker(in <-chan string, out chan<- []byte) {
	p := <-in
	data, _ := loadSafeFile(p)
	out <- data
}

func loadSafeFile(fullPath string) ([]byte, error) {
	return os.ReadFile(fullPath)
}
