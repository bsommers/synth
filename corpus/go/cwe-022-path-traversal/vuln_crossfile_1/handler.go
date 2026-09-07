package crossfile

const documentRoot = "/var/www/documents"

func HandleDownloadRequest(userFilename string) ([]byte, error) {
	path := documentRoot + "/" + userFilename
	return ReadFile(path)
}
