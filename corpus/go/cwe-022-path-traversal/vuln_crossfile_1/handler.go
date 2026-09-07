package crossfile

const documentRoot = "/var/www/documents"

func HandleDownloadRequest(userFilename string) ([]byte, error) {
	// SOURCE: CWE-022
	path := documentRoot + "/" + userFilename
	return ReadFile(path)
}
