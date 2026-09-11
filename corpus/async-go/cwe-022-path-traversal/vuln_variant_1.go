package vuln_variant_1

import (
	"os"
)

// AsyncReadFile loads a file asynchronously inside a goroutine closure without path sanitization.
func AsyncReadFile(baseDir, filename string) <-chan []byte {
	out := make(chan []byte, 1)
	go func() {
		defer close(out)
		// GOLD: CWE-022
		data, _ := os.ReadFile(baseDir + "/" + filename)
		out <- data
	}()
	return out
}
