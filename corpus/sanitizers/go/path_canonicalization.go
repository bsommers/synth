package sanitizers

import (
	"errors"
	"os"
	"path/filepath"
	"strings"
)

const baseDir = "/var/data"

func HandleRead(rawRelpath string) ([]byte, error) {
	cleanBase := filepath.Clean(baseDir)
	target := filepath.Clean(filepath.Join(cleanBase, rawRelpath))
	// Sanitizer Guard: Canonicalization + boundary prefix check
	if !strings.HasPrefix(target, cleanBase+string(filepath.Separator)) {
		return nil, errors.New("path traversal detected")
	}
	// Dangerous sink: file read
	return os.ReadFile(target)
}
