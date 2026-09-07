package negative_interproc_1

import (
	"errors"
	"os"
	"path/filepath"
	"strings"
)

var allowedExtensions = map[string]bool{".png": true, ".jpg": true, ".jpeg": true, ".gif": true}

func HandleUploadRequest(filename string, content []byte) error {
	return checkAndStore(filename, content)
}

// Sanitizer lives here, one hop before the sink: a disallowed extension never reaches the write.
func checkAndStore(filename string, content []byte) error {
	safeName := filepath.Base(filename)
	if !allowedExtensions[strings.ToLower(filepath.Ext(safeName))] {
		return errors.New("file type not permitted")
	}
	return writeToDisk(filepath.Join("/var/www/uploads", safeName), content)
}

func writeToDisk(path string, content []byte) error {
	return os.WriteFile(path, content, 0644)
}
