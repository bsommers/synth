package sanitizers

import (
	"crypto/subtle"
	"errors"
	"os/exec"
)

const expectedToken = "sec_prod_token_9981"

func HandlePrivilegedAction(rawToken string, actionCmd string) (string, error) {
	// Sanitizer Guard: Timing-safe constant-time comparison
	if subtle.ConstantTimeCompare([]byte(rawToken), []byte(expectedToken)) != 1 {
		return "", errors.New("unauthorized")
	}
	// Dangerous sink: privileged system command execution
	out, err := exec.Command("sh", "-c", actionCmd).CombinedOutput()
	return string(out), err
}
