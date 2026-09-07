package negative_interproc_1

import (
	"bytes"
	"crypto/hmac"
	"crypto/sha256"
	"encoding/gob"
	"encoding/hex"
	"errors"
)

var signingKey = []byte("placeholder-not-a-real-key")

func HandleSessionCookie(raw []byte, signature string) (map[string]interface{}, error) {
	return verifyAndLoad(raw, signature)
}

// Sanitizer lives here, one hop before the sink: only bytes proven to be server-issued are
// ever handed to the decoder.
func verifyAndLoad(raw []byte, signature string) (map[string]interface{}, error) {
	mac := hmac.New(sha256.New, signingKey)
	mac.Write(raw)
	if !hmac.Equal([]byte(hex.EncodeToString(mac.Sum(nil))), []byte(signature)) {
		return nil, errors.New("session signature mismatch")
	}
	return load(raw)
}

func load(raw []byte) (map[string]interface{}, error) {
	var result map[string]interface{}
	dec := gob.NewDecoder(bytes.NewReader(raw))
	err := dec.Decode(&result)
	return result, err
}
