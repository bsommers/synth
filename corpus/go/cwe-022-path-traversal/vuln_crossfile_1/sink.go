package crossfile

import "os"

func ReadFile(path string) ([]byte, error) {
	// GOLD: CWE-022
	return os.ReadFile(path)
}
