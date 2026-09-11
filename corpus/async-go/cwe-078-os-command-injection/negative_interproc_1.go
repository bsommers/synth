package negative_interproc_1

import (
	"errors"
	"os/exec"
	"regexp"
)

var validHostname = regexp.MustCompile(`^[a-zA-Z0-9.-]+$`)

// DispatchSafeDiagnostic validates the target against a strict pattern before queuing.
func DispatchSafeDiagnostic(target string) (<-chan []byte, error) {
	if !validHostname.MatchString(target) {
		return nil, errors.New("invalid hostname format")
	}

	ch := make(chan string, 1)
	out := make(chan []byte, 1)
	ch <- target

	go runSafeWorker(ch, out)
	return out, nil
}

func runSafeWorker(in <-chan string, out chan<- []byte) {
	host := <-in
	data, _ := executeSafeCommand(host)
	out <- data
}

func executeSafeCommand(host string) ([]byte, error) {
	return exec.Command("dig", "+short", host).CombinedOutput()
}
