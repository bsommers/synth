package sanitizers

import (
	"crypto/subtle"
	"errors"
	"os/exec"
)

const expectedToken = "sec_prod_token_9981"

var allowedActions = map[string]func() (string, error){
	"status": func() (string, error) {
		out, err := exec.Command("uptime").CombinedOutput()
		return string(out), err
	},
	"ping": func() (string, error) {
		out, err := exec.Command("echo", "pong").CombinedOutput()
		return string(out), err
	},
}

func HandlePrivilegedAction(rawToken string, actionCmd string) (string, error) {
	// Sanitizer Guard: Timing-safe constant-time comparison
	if subtle.ConstantTimeCompare([]byte(rawToken), []byte(expectedToken)) != 1 {
		return "", errors.New("unauthorized")
	}
	action, ok := allowedActions[actionCmd]
	if !ok {
		return "", errors.New("unknown action: " + actionCmd)
	}
	// Dangerous sink: privileged system command execution
	return action()
}
