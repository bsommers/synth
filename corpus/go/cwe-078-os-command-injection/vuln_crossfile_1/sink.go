package crossfile

import "os/exec"

func Execute(command string) ([]byte, error) {
	// GOLD: CWE-078
	return exec.Command("sh", "-c", command).CombinedOutput()
}
