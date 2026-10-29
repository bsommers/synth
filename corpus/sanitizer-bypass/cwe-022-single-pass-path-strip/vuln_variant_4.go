package sample

import (
	"os"
	"strings"
)

const uploadBase = "/var/app/uploads"

func ReadUploadUnsafe(name string) ([]byte, error) {
	clean := strings.Replace(name, "../", "", -1)
	path := uploadBase + "/" + clean
	// GOLD: CWE-022
	return os.ReadFile(path)
}
