package vuln_interproc_1

import (
	"io"
	"net/http"
)

func HandlePreviewRequest(userSuppliedURL string) (io.ReadCloser, error) {
	// SOURCE: CWE-918
	return buildPreview(userSuppliedURL)
}

func buildPreview(target string) (io.ReadCloser, error) {
	return fetch(target)
}

func fetch(url string) (io.ReadCloser, error) {
	// GOLD: CWE-918
	resp, err := http.Get(url)
	if err != nil {
		return nil, err
	}
	return resp.Body, nil
}
