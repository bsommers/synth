package vuln_interproc_1

import "os"

func HandleDownloadRequest(userFilename string) ([]byte, error) {
	return resolveAndRead("/var/www/documents", userFilename)
}

func resolveAndRead(baseDir, userFilename string) ([]byte, error) {
	return readFile(baseDir + "/" + userFilename)
}

func readFile(path string) ([]byte, error) {
	// GOLD: CWE-022
	return os.ReadFile(path)
}
