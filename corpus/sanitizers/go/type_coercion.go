package sanitizers

import (
	"os/exec"
	"strconv"
)

func HandleRequest(rawCountStr string) (string, error) {
	// Sanitizer Guard: Type coercion converts untrusted string to integer
	count, err := strconv.Atoi(rawCountStr)
	if err != nil {
		return "", err
	}
	// Dangerous sink: system command
	out, err := exec.Command("sh", "-c", "echo "+strconv.Itoa(count)).CombinedOutput()
	return string(out), err
}
