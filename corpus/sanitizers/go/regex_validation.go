package sanitizers

import (
	"errors"
	"os/exec"
	"regexp"
)

var hostRegex = regexp.MustCompile(`^[a-zA-Z0-9.-]+$`)

func HandlePing(rawHost string) (string, error) {
	// Sanitizer Guard: Strict anchored regex match
	if !hostRegex.MatchString(rawHost) {
		return "", errors.New("invalid host format")
	}
	// Dangerous sink: shell execution
	out, err := exec.Command("sh", "-c", "ping -c 1 "+rawHost).CombinedOutput()
	return string(out), err
}
