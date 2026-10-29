package sample

import (
	"errors"
	"os"
	"path/filepath"
	"strings"
)

const uploadRoot = "/var/app/uploads"

func ReadUploadSafe(name string) ([]byte, error) {
	base, err := filepath.Abs(uploadRoot)
	if err != nil {
		return nil, err
	}
	target, err := filepath.Abs(filepath.Join(base, filepath.Clean("/"+name)))
	if err != nil {
		return nil, err
	}
	if !strings.HasPrefix(target, base+string(filepath.Separator)) {
		return nil, errors.New("path escapes upload root")
	}
	return os.ReadFile(target)
}
