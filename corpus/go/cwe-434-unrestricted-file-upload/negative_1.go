package negative_1

import (
	"crypto/rand"
	"encoding/hex"
	"errors"
	"os"
	"path/filepath"
	"strings"
)

var allowedExtensions = map[string]bool{".png": true, ".jpg": true, ".jpeg": true, ".pdf": true}

func SaveUpload(uploadDir, filename string, content []byte) error {
	ext := strings.ToLower(filepath.Ext(filename))
	if !allowedExtensions[ext] {
		return errors.New("file type not allowed")
	}
	b := make([]byte, 16)
	if _, err := rand.Read(b); err != nil {
		return err
	}
	safeName := hex.EncodeToString(b) + ext
	return os.WriteFile(filepath.Join(uploadDir, safeName), content, 0644)
}
