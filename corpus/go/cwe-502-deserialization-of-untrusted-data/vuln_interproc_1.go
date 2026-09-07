package vuln_interproc_1

import (
	"bytes"
	"encoding/base64"
	"encoding/gob"
)

func HandleSessionCookie(encoded string) (map[string]interface{}, error) {
	// SOURCE: CWE-502
	raw, err := base64.StdEncoding.DecodeString(encoded)
	if err != nil {
		return nil, err
	}
	return decodeSession(raw)
}

func decodeSession(raw []byte) (map[string]interface{}, error) {
	return load(raw)
}

func load(raw []byte) (map[string]interface{}, error) {
	var result map[string]interface{}
	dec := gob.NewDecoder(bytes.NewReader(raw))
	// GOLD: CWE-502
	err := dec.Decode(&result)
	return result, err
}
