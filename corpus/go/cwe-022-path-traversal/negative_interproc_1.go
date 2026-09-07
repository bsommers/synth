package negative_interproc_1

import (
	"os"
	"path/filepath"
)

const documentRoot = "/var/www/documents"

func HandleDownloadRequest(userFilename string) ([]byte, error) {
	return stripAndRead(userFilename)
}

// Sanitizer lives here, one hop before the sink: any directory component is discarded, so the
// path handed onward can only ever name a file directly inside the document root.
func stripAndRead(userFilename string) ([]byte, error) {
	safeName := filepath.Base(userFilename)
	return readFile(filepath.Join(documentRoot, safeName))
}

func readFile(path string) ([]byte, error) {
	return os.ReadFile(path)
}
