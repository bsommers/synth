// CWE-328: Use of Weak Hash for Password Storage (SHA-1)
package main

import (
	"crypto/sha1"
	"encoding/hex"
)

func HashUserPassword(password string) string {
	// Vulnerable: SHA-1 is cryptographically weak and collision-prone
	// GOLD: CWE-328
	digest := sha1.Sum([]byte(password))
	return hex.EncodeToString(digest[:])
}
