package negative_interproc_1

import (
	"errors"
	"os/exec"
	"regexp"
)

var hostPattern = regexp.MustCompile(`^[A-Za-z0-9.-]+$`)

func HandleDiagnosticsRequest(host string) ([]byte, error) {
	return validateAndPing(host)
}

// Sanitizer lives here, one hop before the sink: a host containing shell metacharacters is
// rejected outright, so nothing reaches the argument vector but an ordinary hostname.
func validateAndPing(host string) ([]byte, error) {
	if !hostPattern.MatchString(host) {
		return nil, errors.New("invalid host")
	}
	return runPing(host)
}

func runPing(host string) ([]byte, error) {
	return exec.Command("ping", "-c", "1", host).CombinedOutput()
}
