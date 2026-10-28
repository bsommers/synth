// Safe Message Authentication: HMAC-SHA256 with key
package main

import (
	"crypto/hmac"
	"crypto/sha256"
	"encoding/hex"
)

func ComputeSafeHMAC(secret []byte, message []byte) string {
	mac := hmac.New(sha256.New, secret)
	mac.Write(message)
	return hex.EncodeToString(mac.Sum(nil))
}
