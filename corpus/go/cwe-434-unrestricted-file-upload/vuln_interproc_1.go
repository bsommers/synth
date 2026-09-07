package vuln_interproc_1

import "os"

func HandleUploadRequest(filename string, content []byte) error {
	// SOURCE: CWE-434
	return store(filename, content)
}

func store(filename string, content []byte) error {
	return writeToDisk("/var/www/uploads/"+filename, content)
}

func writeToDisk(path string, content []byte) error {
	// GOLD: CWE-434
	return os.WriteFile(path, content, 0644)
}
