package negative_2

import (
	"bytes"
	"errors"
	"os"
	"path/filepath"
)

var pngSignature = []byte{0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A}

func StoreVerifiedPNG(storageDir, storageID string, payload []byte) error {
	if len(payload) < len(pngSignature) || !bytes.Equal(payload[:len(pngSignature)], pngSignature) {
		return errors.New("payload is not a valid PNG image")
	}
	base := filepath.Base(storageID)
	dest := filepath.Join(storageDir, base+".png")
	return os.WriteFile(dest, payload, 0600)
}
